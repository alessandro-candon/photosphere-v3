"""Unit tests for `photosphere deploy` and CloudRunDeployer."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any
from unittest.mock import MagicMock, patch

import pytest
from click.testing import CliRunner

from photosphere.deploy.deployer import (
    DEFAULT_SSR_IMAGE,
    CloudRunDeployer,
    DeployError,
    DeployOptions,
    validate_cloud_run_region,
    validate_service_name,
)
from photosphere.main import cli
from photosphere.models.config import (
    AuthConfig,
    FirebaseConfig,
    GcpConfig,
    PhotosphereConfig,
    PipelineConfig,
    StorageConfig,
)
from photosphere.storage.rest_client import RestApiError


def _sample_config(*, location: str = "europe-west8") -> PhotosphereConfig:
    return PhotosphereConfig(
        version=1,
        gcp=GcpConfig(project_id="my-gcp-proj", location=location),
        storage=StorageConfig(
            media_bucket="my-media-bucket",
            media_storage_class="ARCHIVE",
            data_bucket="my-data-bucket",
            data_storage_class="STANDARD",
        ),
        firebase=FirebaseConfig(
            project_id="my-gcp-proj",
            app_id="1:123456:web:abcdef",
            api_key="AIzaFakeKey",
            auth_domain="my-gcp-proj.firebaseapp.com",
            storage_bucket="my-media-bucket",
            messaging_sender_id="123456",
        ),
        auth=AuthConfig(
            allowed_emails=["alice@example.com", "bob@example.com"],
            admin_email="alice@example.com",
        ),
        pipeline=PipelineConfig(default_lang="en", target_lang="it"),
    )


class FakeRestClient:
    """In-memory stub for GoogleRestClient recording all REST calls."""

    def __init__(self, responses: dict[tuple[str, str], Any]) -> None:
        self.responses = responses
        self.calls: list[tuple[str, str, dict[str, Any] | None]] = []
        self.polled: list[str] = []

    def request_json(
        self,
        method: str,
        url: str,
        *,
        json_body: Any = None,
        params: dict[str, str] | None = None,
        headers: dict[str, str] | None = None,
        allow_statuses: Any = (),
        retry_without_quota_header: bool = False,
    ) -> tuple[int, dict[str, Any]]:
        _ = (params, headers, allow_statuses, retry_without_quota_header)
        self.calls.append((method, url, json_body))
        key = (method, url)
        if key not in self.responses:
            raise AssertionError(f"Unexpected REST call: {method} {url}")
        outcome = self.responses[key]
        if isinstance(outcome, Exception):
            raise outcome
        return outcome

    def poll_lro(
        self,
        operation_url: str,
        *,
        timeout_seconds: float = 180.0,
        interval_seconds: float = 2.0,
    ) -> dict[str, Any]:
        _ = (timeout_seconds, interval_seconds)
        self.polled.append(operation_url)
        key = ("LRO", operation_url)
        if key in self.responses:
            return self.responses[key]
        return {}

    def enable_services(self, project_id: str, service_ids: list[str]) -> None:
        url = (
            f"https://serviceusage.googleapis.com/v1/projects/{project_id}"
            "/services:batchEnable"
        )
        _, data = self.request_json(
            "POST",
            url,
            json_body={"serviceIds": list(service_ids)},
            retry_without_quota_header=True,
        )
        if not data.get("done") and data.get("name"):
            self.poll_lro(f"https://serviceusage.googleapis.com/v1/{data['name']}")


def test_first_deploy_creates_service_sets_iam_and_adds_auth_domain() -> None:
    cfg = _sample_config()
    svc_base = (
        "https://run.googleapis.com/v2/projects/my-gcp-proj"
        "/locations/europe-west8/services"
    )
    svc_url = f"{svc_base}/photosphere-ssr"
    idtk_url = (
        "https://identitytoolkit.googleapis.com/admin/v2/projects/my-gcp-proj/config"
    )

    rest = FakeRestClient(
        {
            (
                "POST",
                "https://serviceusage.googleapis.com/v1/projects/my-gcp-proj/services:batchEnable",
            ): (200, {"done": True}),
            ("GET", svc_url): (404, {}),
            ("POST", svc_base): (
                200,
                {
                    "name": (
                        "projects/my-gcp-proj/locations/europe-west8"
                        "/operations/op-create"
                    ),
                    "done": False,
                },
            ),
            (
                "LRO",
                "https://run.googleapis.com/v2/projects/my-gcp-proj"
                "/locations/europe-west8/operations/op-create",
            ): {"uri": "https://photosphere-ssr-abc123-oc.a.run.app"},
            ("GET", f"{svc_url}:getIamPolicy"): (200, {"etag": "e1", "bindings": []}),
            ("POST", f"{svc_url}:setIamPolicy"): (200, {}),
            ("GET", idtk_url): (
                200,
                {"authorizedDomains": ["localhost", "my-gcp-proj.firebaseapp.com"]},
            ),
            ("PATCH", idtk_url): (200, {}),
        }
    )

    deployer = CloudRunDeployer(rest)  # type: ignore[arg-type]
    result = deployer.deploy(cfg, DeployOptions(region="europe-west8"))

    assert result.created is True
    assert result.session_secret_reused is False
    assert result.auth_domain_added is True
    assert result.service_url == "https://photosphere-ssr-abc123-oc.a.run.app"
    assert result.image == DEFAULT_SSR_IMAGE
    assert result.warnings == []

    # Verify container env vars on create payload
    create_payload = next(
        body for method, url, body in rest.calls if method == "POST" and url == svc_base
    )
    assert create_payload is not None
    env_dict = {
        e["name"]: e["value"]
        for e in create_payload["template"]["containers"][0]["env"]
    }
    assert env_dict["PHOTOSPHERE_MOUNTED_VOLUME_PATH"] == "/tmp/photosphere-cache"
    assert env_dict["PHOTOSPHERE_MEDIA_CACHE_MAX_BYTES"] == str(128 * 1024 * 1024)
    assert env_dict["PHOTOSPHERE_MEDIA_CACHE_MAX_VIDEO_BYTES"] == "0"
    assert env_dict["ALLOWED_EMAILS"] == "alice@example.com,bob@example.com"
    assert env_dict["ADMIN_EMAIL"] == "alice@example.com"
    assert len(env_dict["PHOTOSPHERE_SESSION_SECRET"]) == 64

    # Verify allUsers invoker binding was set
    iam_payload = next(
        body
        for method, url, body in rest.calls
        if method == "POST" and url == f"{svc_url}:setIamPolicy"
    )
    assert iam_payload == {
        "policy": {
            "etag": "e1",
            "bindings": [{"role": "roles/run.invoker", "members": ["allUsers"]}],
        }
    }

    # Verify Firebase Auth authorized domain was appended
    patch_domains = next(
        body
        for method, url, body in rest.calls
        if method == "PATCH" and url == idtk_url
    )
    assert patch_domains == {
        "authorizedDomains": [
            "localhost",
            "my-gcp-proj.firebaseapp.com",
            "photosphere-ssr-abc123-oc.a.run.app",
        ]
    }


def test_redeploy_reuses_session_secret_and_is_idempotent() -> None:
    cfg = _sample_config()
    svc_url = (
        "https://run.googleapis.com/v2/projects/my-gcp-proj"
        "/locations/europe-west8/services/photosphere-ssr"
    )
    idtk_url = (
        "https://identitytoolkit.googleapis.com/admin/v2/projects/my-gcp-proj/config"
    )

    existing_service = {
        "uri": "https://photosphere-ssr-abc123-oc.a.run.app",
        "template": {
            "containers": [
                {
                    "env": [
                        {
                            "name": "PHOTOSPHERE_SESSION_SECRET",
                            "value": "existing-secret-value-1234567890",
                        }
                    ]
                }
            ]
        },
    }

    rest = FakeRestClient(
        {
            (
                "POST",
                "https://serviceusage.googleapis.com/v1/projects/my-gcp-proj/services:batchEnable",
            ): (200, {"done": True}),
            ("GET", svc_url): (200, existing_service),
            ("PATCH", svc_url): (
                200,
                {
                    "done": True,
                    "response": {"uri": "https://photosphere-ssr-abc123-oc.a.run.app"},
                },
            ),
            ("GET", f"{svc_url}:getIamPolicy"): (
                200,
                {"bindings": [{"role": "roles/run.invoker", "members": ["allUsers"]}]},
            ),
            ("GET", idtk_url): (
                200,
                {"authorizedDomains": ["photosphere-ssr-abc123-oc.a.run.app"]},
            ),
        }
    )

    deployer = CloudRunDeployer(rest)  # type: ignore[arg-type]
    result = deployer.deploy(cfg, DeployOptions(region="europe-west8"))

    assert result.created is False
    assert result.session_secret_reused is True
    assert result.auth_domain_added is False

    patch_payload = next(
        body for method, url, body in rest.calls if method == "PATCH" and url == svc_url
    )
    assert patch_payload is not None
    env_dict = {
        e["name"]: e["value"] for e in patch_payload["template"]["containers"][0]["env"]
    }
    assert env_dict["PHOTOSPHERE_SESSION_SECRET"] == "existing-secret-value-1234567890"
    # Ensure setIamPolicy and Identity Toolkit PATCH were skipped (already configured)
    assert not any(url.endswith(":setIamPolicy") for _, url, _ in rest.calls)
    assert not any(
        method == "PATCH" and url == idtk_url for method, url, _ in rest.calls
    )


def test_auth_domain_403_produces_warning_without_failing_deploy() -> None:
    cfg = _sample_config()
    svc_url = (
        "https://run.googleapis.com/v2/projects/my-gcp-proj"
        "/locations/europe-west8/services/photosphere-ssr"
    )
    idtk_url = (
        "https://identitytoolkit.googleapis.com/admin/v2/projects/my-gcp-proj/config"
    )

    rest = FakeRestClient(
        {
            (
                "POST",
                "https://serviceusage.googleapis.com/v1/projects/my-gcp-proj/services:batchEnable",
            ): (200, {"done": True}),
            ("GET", svc_url): (200, {"template": {"containers": [{"env": []}]}}),
            ("PATCH", svc_url): (
                200,
                {
                    "done": True,
                    "response": {"uri": "https://photosphere-ssr-abc123-oc.a.run.app"},
                },
            ),
            ("GET", f"{svc_url}:getIamPolicy"): (
                200,
                {"bindings": [{"role": "roles/run.invoker", "members": ["allUsers"]}]},
            ),
            ("GET", idtk_url): RestApiError(403, "Permission denied"),
        }
    )

    deployer = CloudRunDeployer(rest)  # type: ignore[arg-type]
    result = deployer.deploy(cfg, DeployOptions(region="europe-west8"))

    assert result.service_url == "https://photosphere-ssr-abc123-oc.a.run.app"
    assert result.auth_domain_added is False
    assert len(result.warnings) == 1
    assert "photosphere-ssr-abc123-oc.a.run.app" in result.warnings[0]


def test_region_and_service_name_validation() -> None:
    assert validate_cloud_run_region("Europe-West8") == "europe-west8"
    with pytest.raises(DeployError, match="Multi-regions"):
        validate_cloud_run_region("EU")
    with pytest.raises(DeployError, match="Multi-regions"):
        validate_cloud_run_region("US")

    assert validate_service_name("photosphere-ssr") == "photosphere-ssr"
    with pytest.raises(DeployError, match="Invalid Cloud Run service name"):
        validate_service_name("123-invalid")


def test_cli_deploy_dry_run_redacts_secret_and_skips_network(tmp_path: Path) -> None:
    cfg = _sample_config()
    cfg_path = tmp_path / "photosphere.config.json"
    cfg_path.write_text(cfg.model_dump_json(indent=2), encoding="utf-8")

    runner = CliRunner()
    with patch("photosphere.storage.rest_client.GoogleRestClient") as mock_rest:
        res = runner.invoke(
            cli,
            [
                "-y",
                "--config-file",
                str(cfg_path),
                "deploy",
                "--dry-run",
                "--media-cache-mb",
                "64",
            ],
        )

    assert res.exit_code == 0, res.output
    mock_rest.assert_not_called()
    parsed = json.loads(res.output)
    assert parsed["project_id"] == "my-gcp-proj"
    assert parsed["region"] == "europe-west8"
    container = parsed["service"]["template"]["containers"][0]
    assert container["image"] == DEFAULT_SSR_IMAGE
    env_dict = {e["name"]: e["value"] for e in container["env"]}
    assert env_dict["PHOTOSPHERE_SESSION_SECRET"] == "<redacted-session-secret>"
    assert env_dict["PHOTOSPHERE_MEDIA_CACHE_MAX_BYTES"] == str(64 * 1024 * 1024)


def test_cli_deploy_invokes_deployer_and_prints_url(tmp_path: Path) -> None:
    cfg = _sample_config()
    cfg_path = tmp_path / "photosphere.config.json"
    cfg_path.write_text(cfg.model_dump_json(indent=2), encoding="utf-8")

    fake_deployer = MagicMock()
    fake_deployer.deploy.return_value = MagicMock(
        created=True,
        service_name="photosphere-ssr",
        service_url="https://photosphere-ssr-xyz-oc.a.run.app",
        service_urls=[
            "https://photosphere-ssr-xyz-oc.a.run.app",
            "https://photosphere-ssr-123456789.europe-west8.run.app",
        ],
        authorized_domains=[
            "photosphere-ssr-xyz-oc.a.run.app",
            "photosphere-ssr-123456789.europe-west8.run.app",
        ],
        image=DEFAULT_SSR_IMAGE,
        session_secret_reused=False,
        auth_domain_added=True,
        warnings=[],
    )

    runner = CliRunner()
    with (
        patch("photosphere.storage.rest_client.GoogleRestClient"),
        patch(
            "photosphere.deploy.deployer.CloudRunDeployer", return_value=fake_deployer
        ),
    ):
        res = runner.invoke(
            cli,
            ["-y", "--config-file", str(cfg_path), "deploy"],
        )

    assert res.exit_code == 0, res.output
    assert "https://photosphere-ssr-xyz-oc.a.run.app" in res.output
    assert "https://photosphere-ssr-123456789.europe-west8.run.app" in res.output
    assert "Created Cloud Run service 'photosphere-ssr'" in res.output


def test_deploy_whitelists_all_cloud_run_urls_and_extra_domains() -> None:
    cfg = _sample_config()
    svc_url = (
        "https://run.googleapis.com/v2/projects/my-gcp-proj"
        "/locations/europe-west8/services/photosphere-ssr"
    )
    idtk_url = (
        "https://identitytoolkit.googleapis.com/admin/v2/projects/my-gcp-proj/config"
    )

    hash_url = "https://photosphere-ssr-abc123-oc.a.run.app"
    deterministic_url = "https://photosphere-ssr-987654321.europe-west8.run.app"

    rest = FakeRestClient(
        {
            (
                "POST",
                "https://serviceusage.googleapis.com/v1/projects/my-gcp-proj/services:batchEnable",
            ): (200, {"done": True}),
            (
                "GET",
                svc_url,
            ): (
                200,
                {
                    "uri": hash_url,
                    "urls": [deterministic_url, hash_url],
                    "template": {"containers": [{"env": []}]},
                },
            ),
            ("PATCH", svc_url): (
                200,
                {
                    "done": True,
                    "response": {
                        "uri": hash_url,
                        "urls": [deterministic_url, hash_url],
                    },
                },
            ),
            ("GET", f"{svc_url}:getIamPolicy"): (
                200,
                {"bindings": [{"role": "roles/run.invoker", "members": ["allUsers"]}]},
            ),
            ("GET", idtk_url): (
                200,
                {"authorizedDomains": ["localhost", "my-gcp-proj.firebaseapp.com"]},
            ),
            ("PATCH", idtk_url): (200, {}),
        }
    )

    deployer = CloudRunDeployer(rest)  # type: ignore[arg-type]
    result = deployer.deploy(
        cfg,
        DeployOptions(
            region="europe-west8",
            extra_auth_domains=("photos.example.com",),
        ),
    )

    assert result.auth_domain_added is True
    assert result.service_urls == [hash_url, deterministic_url]
    assert result.authorized_domains == [
        "photosphere-ssr-abc123-oc.a.run.app",
        "photosphere-ssr-987654321.europe-west8.run.app",
        "photos.example.com",
    ]
    patch_domains = next(
        body
        for method, url, body in rest.calls
        if method == "PATCH" and url == idtk_url
    )
    assert patch_domains == {
        "authorizedDomains": [
            "localhost",
            "my-gcp-proj.firebaseapp.com",
            "photosphere-ssr-abc123-oc.a.run.app",
            "photosphere-ssr-987654321.europe-west8.run.app",
            "photos.example.com",
        ]
    }


def test_cli_deploy_json_and_storage_sync_error(tmp_path: Path) -> None:
    from photosphere.deploy.deployer import DeployResult
    from photosphere.storage.gcs_client import StorageSyncError

    cfg = _sample_config()
    cfg_path = tmp_path / "photosphere.config.json"
    cfg_path.write_text(cfg.model_dump_json(indent=2), encoding="utf-8")

    fake_deployer = MagicMock()
    fake_deployer.deploy.return_value = DeployResult(
        project_id="my-gcp-proj",
        region="europe-west8",
        service_name="photosphere-ssr",
        image=DEFAULT_SSR_IMAGE,
        service_url="https://photosphere-ssr-xyz.a.run.app",
        created=True,
        session_secret_reused=False,
        auth_domain_added=True,
        service_urls=["https://photosphere-ssr-xyz.a.run.app"],
        authorized_domains=["photosphere-ssr-xyz.a.run.app"],
    )

    runner = CliRunner()
    with (
        patch("photosphere.storage.rest_client.GoogleRestClient"),
        patch(
            "photosphere.deploy.deployer.CloudRunDeployer", return_value=fake_deployer
        ),
    ):
        res_json = runner.invoke(
            cli, ["-y", "--config-file", str(cfg_path), "deploy", "--json"]
        )
    assert res_json.exit_code == 0, res_json.output
    payload = json.loads(res_json.output)
    assert payload["service_url"] == "https://photosphere-ssr-xyz.a.run.app"
    assert payload["created"] is True

    with patch(
        "photosphere.storage.rest_client.GoogleRestClient",
        side_effect=StorageSyncError("missing creds"),
    ):
        res_err = runner.invoke(cli, ["-y", "--config-file", str(cfg_path), "deploy"])
    assert res_err.exit_code != 0
    assert "missing creds" in res_err.output
