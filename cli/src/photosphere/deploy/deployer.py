"""Idempotent Google Cloud Run Admin API v2 deployer for Photosphere SSR."""

from __future__ import annotations

import re
import secrets
from dataclasses import dataclass, field
from typing import Any
from urllib.parse import urlparse

from photosphere.init.models import PhotosphereConfig
from photosphere.init.rest_client import GoogleRestClient, RestApiError

DEFAULT_SSR_IMAGE = (
    "europe-west8-docker.pkg.dev/photosphere-public/photosphere/photosphere-ssr:latest"
)
DEFAULT_SERVICE_NAME = "photosphere-ssr"
DEFAULT_CONTAINER_PORT = 3000
DEFAULT_MOUNTED_VOLUME_PATH = "/tmp/photosphere-cache"
DEFAULT_MEDIA_CACHE_BYTES = 128 * 1024 * 1024  # 128 MiB
DEFAULT_MAX_VIDEO_CACHE_BYTES = 0  # Stream videos without filling /tmp RAM

_CLOUD_RUN_REGION_RE = re.compile(r"^[a-z]+-[a-z]+[0-9]+$")
_SERVICE_NAME_RE = re.compile(r"^[a-z](?:[a-z0-9-]{0,47}[a-z0-9])?$")


class DeployError(RuntimeError):
    """Raised when Cloud Run deployment validation or API calls fail."""


@dataclass(frozen=True)
class DeployOptions:
    """Parameters controlling a Cloud Run SSR deployment."""

    image: str = DEFAULT_SSR_IMAGE
    service_name: str = DEFAULT_SERVICE_NAME
    region: str = "europe-west8"
    memory: str = "1Gi"
    cpu: str = "1"
    min_instances: int = 0
    max_instances: int = 1
    timeout_seconds: int = 300
    media_cache_max_bytes: int = DEFAULT_MEDIA_CACHE_BYTES
    max_video_cache_bytes: int = DEFAULT_MAX_VIDEO_CACHE_BYTES
    session_secret: str | None = None
    rotate_session_secret: bool = False
    allow_unauthenticated: bool = True
    configure_auth_domain: bool = True
    extra_auth_domains: tuple[str, ...] = ()


@dataclass(frozen=True)
class DeployResult:
    """Outcome of a Cloud Run deployment."""

    project_id: str
    region: str
    service_name: str
    image: str
    service_url: str
    created: bool
    session_secret_reused: bool
    auth_domain_added: bool
    service_urls: list[str] = field(default_factory=list)
    authorized_domains: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)


def validate_cloud_run_region(region: str) -> str:
    """Validate that a region is a concrete GCP region (not EU/US multi-region)."""
    cleaned = region.strip().lower()
    if not _CLOUD_RUN_REGION_RE.match(cleaned):
        raise DeployError(
            f"Invalid Cloud Run region '{region}'. "
            "Multi-regions (e.g. EU, US) are not supported by Cloud Run; "
            "pass an explicit --region such as 'europe-west8' or 'europe-west1'."
        )
    return cleaned


def validate_service_name(service_name: str) -> str:
    """Validate a Cloud Run service name (RFC 1035 lowercase label, max 49 chars)."""
    cleaned = service_name.strip().lower()
    if not _SERVICE_NAME_RE.match(cleaned):
        raise DeployError(
            f"Invalid Cloud Run service name '{service_name}'. "
            "Use lowercase letters, digits, and hyphens, starting with a letter."
        )
    return cleaned


def extract_service_urls(service: dict[str, Any] | None) -> list[str]:
    """Extract all unique HTTPS URLs (`uri` and `urls`) from a Cloud Run v2 Service."""
    if not isinstance(service, dict):
        return []
    collected: list[str] = []
    primary = service.get("uri")
    if isinstance(primary, str) and primary.strip():
        collected.append(primary.strip())
    raw_urls = service.get("urls")
    if isinstance(raw_urls, list):
        for item in raw_urls:
            if isinstance(item, str) and item.strip():
                cleaned = item.strip()
                if cleaned not in collected:
                    collected.append(cleaned)
    return collected


def extract_hostnames(urls_or_domains: list[str]) -> list[str]:
    """Extract unique lowercased hostnames from full URLs or bare domain strings."""
    hostnames: list[str] = []
    for raw in urls_or_domains:
        cleaned = raw.strip()
        if not cleaned:
            continue
        parsed = urlparse(cleaned if "://" in cleaned else f"https://{cleaned}")
        host = (parsed.hostname or "").strip().lower()
        if host and host not in hostnames:
            hostnames.append(host)
    return hostnames


def extract_existing_env_var(service: dict[str, Any] | None, name: str) -> str | None:
    """Extract an environment variable value from an existing Cloud Run v2 Service."""
    if not service:
        return None
    template = service.get("template")
    if not isinstance(template, dict):
        return None
    containers = template.get("containers")
    if not isinstance(containers, list) or not containers:
        return None
    first_container = containers[0]
    if not isinstance(first_container, dict):
        return None
    env_list = first_container.get("env")
    if not isinstance(env_list, list):
        return None
    for item in env_list:
        if isinstance(item, dict) and item.get("name") == name:
            value = item.get("value")
            if isinstance(value, str) and value.strip():
                return value.strip()
    return None


def resolve_session_secret(
    existing_service: dict[str, Any] | None,
    options: DeployOptions,
) -> tuple[str, bool]:
    """Return (secret_value, reused_existing) for PHOTOSPHERE_SESSION_SECRET."""
    if options.session_secret and options.session_secret.strip():
        return options.session_secret.strip(), False
    if not options.rotate_session_secret:
        existing = extract_existing_env_var(
            existing_service, "PHOTOSPHERE_SESSION_SECRET"
        )
        if existing:
            return existing, True
    return secrets.token_hex(32), False


def build_ssr_env_vars(
    config: PhotosphereConfig,
    options: DeployOptions,
    session_secret: str,
) -> list[dict[str, str]]:
    """Map PhotosphereConfig + DeployOptions into Cloud Run container env vars."""
    env_map: dict[str, str] = {
        "NODE_ENV": "production",
        "NITRO_HOST": "0.0.0.0",
        "NITRO_PORT": str(DEFAULT_CONTAINER_PORT),
        "GCP_PROJECT_ID": config.gcp.project_id,
        "GCP_LOCATION": config.gcp.location,
        "FIREBASE_API_KEY": config.firebase.api_key,
        "FIREBASE_AUTH_DOMAIN": config.firebase.auth_domain,
        "FIREBASE_PROJECT_ID": config.firebase.project_id,
        "FIREBASE_STORAGE_BUCKET": config.firebase.storage_bucket,
        "FIREBASE_APP_ID": config.firebase.app_id,
        "FIREBASE_MESSAGING_SENDER_ID": config.firebase.messaging_sender_id,
        "PHOTOSPHERE_MEDIA_BUCKET": config.storage.media_bucket,
        "PHOTOSPHERE_MEDIA_STORAGE_CLASS": config.storage.media_storage_class,
        "PHOTOSPHERE_DATA_BUCKET": config.storage.data_bucket,
        "PHOTOSPHERE_DATA_STORAGE_CLASS": config.storage.data_storage_class,
        "ALLOWED_EMAILS": ",".join(config.auth.allowed_emails),
        "ADMIN_EMAIL": config.auth.admin_email,
        "NUXT_PUBLIC_DEFAULT_LANG": config.pipeline.default_lang,
        "PHOTOSPHERE_TARGET_LANG": config.pipeline.target_lang,
        "PHOTOSPHERE_MOUNTED_VOLUME_PATH": DEFAULT_MOUNTED_VOLUME_PATH,
        "PHOTOSPHERE_MEDIA_CACHE_MAX_BYTES": str(options.media_cache_max_bytes),
        "PHOTOSPHERE_MEDIA_CACHE_MAX_VIDEO_BYTES": str(options.max_video_cache_bytes),
        "PHOTOSPHERE_SESSION_SECRET": session_secret,
    }
    return [{"name": key, "value": value} for key, value in env_map.items()]


def build_service_payload(
    config: PhotosphereConfig,
    options: DeployOptions,
    session_secret: str,
) -> dict[str, Any]:
    """Construct the Cloud Run Admin API v2 Service specification."""
    return {
        "ingress": "INGRESS_TRAFFIC_ALL",
        "template": {
            "scaling": {
                "minInstanceCount": options.min_instances,
                "maxInstanceCount": options.max_instances,
            },
            "timeout": f"{options.timeout_seconds}s",
            "containers": [
                {
                    "image": options.image,
                    "ports": [{"containerPort": DEFAULT_CONTAINER_PORT}],
                    "resources": {
                        "limits": {
                            "cpu": options.cpu,
                            "memory": options.memory,
                        },
                        "cpuIdle": True,
                        "startupCpuBoost": True,
                    },
                    "startupProbe": {
                        "httpGet": {
                            "path": "/api/healthz",
                            "port": DEFAULT_CONTAINER_PORT,
                        },
                        "initialDelaySeconds": 2,
                        "timeoutSeconds": 5,
                        "periodSeconds": 5,
                        "failureThreshold": 12,
                    },
                    "env": build_ssr_env_vars(config, options, session_secret),
                }
            ],
        },
    }


class CloudRunDeployer:
    """Deploys Photosphere SSR to Cloud Run via Google REST APIs."""

    def __init__(self, rest_client: GoogleRestClient) -> None:
        self._rest = rest_client

    def enable_cloud_run_api(self, project_id: str) -> None:
        """Enable run.googleapis.com and identitytoolkit.googleapis.com."""
        url = (
            f"https://serviceusage.googleapis.com/v1/projects/{project_id}"
            "/services:batchEnable"
        )
        _, data = self._rest.request_json(
            "POST",
            url,
            json_body={
                "serviceIds": ["run.googleapis.com", "identitytoolkit.googleapis.com"]
            },
            retry_without_quota_header=True,
        )
        if not data.get("done") and data.get("name"):
            self._rest.poll_lro(
                f"https://serviceusage.googleapis.com/v1/{data['name']}"
            )

    def get_existing_service(
        self, project_id: str, region: str, service_name: str
    ) -> dict[str, Any] | None:
        """Fetch an existing Cloud Run v2 Service or return None if not found."""
        url = (
            f"https://run.googleapis.com/v2/projects/{project_id}"
            f"/locations/{region}/services/{service_name}"
        )
        status, data = self._rest.request_json("GET", url, allow_statuses=(404,))
        if status == 404:
            return None
        return data

    def upsert_service(
        self,
        project_id: str,
        region: str,
        service_name: str,
        payload: dict[str, Any],
        *,
        exists: bool,
    ) -> list[str]:
        """Create or update the Cloud Run service and return all live serving URLs."""
        if exists:
            url = (
                f"https://run.googleapis.com/v2/projects/{project_id}"
                f"/locations/{region}/services/{service_name}"
            )
            _, op = self._rest.request_json("PATCH", url, json_body=payload)
        else:
            url = (
                f"https://run.googleapis.com/v2/projects/{project_id}"
                f"/locations/{region}/services"
            )
            _, op = self._rest.request_json(
                "POST",
                url,
                params={"serviceId": service_name},
                json_body=payload,
            )

        result = op
        if not op.get("done") and op.get("name"):
            result = self._rest.poll_lro(
                f"https://run.googleapis.com/v2/{op['name']}",
                timeout_seconds=300.0,
            )
        elif isinstance(op.get("response"), dict):
            result = op["response"]

        urls = extract_service_urls(result)
        # Always refresh if `urls` wasn't included on the LRO payload so we capture
        # both the deterministic `<svc>-<project_number>.<region>.run.app` URL and
        # the regional hash `<svc>-<hash>-<code>.a.run.app` URL.
        if not urls or not isinstance(result.get("urls"), list):
            refreshed = self.get_existing_service(project_id, region, service_name)
            for extra_url in extract_service_urls(refreshed):
                if extra_url not in urls:
                    urls.append(extra_url)
        if not urls:
            raise DeployError(
                f"Cloud Run service '{service_name}' deployed, but no URI was returned."
            )
        return urls

    def ensure_public_invoker(
        self, project_id: str, region: str, service_name: str
    ) -> None:
        """Grant roles/run.invoker to allUsers so browsers can load the login page."""
        base = (
            f"https://run.googleapis.com/v2/projects/{project_id}"
            f"/locations/{region}/services/{service_name}"
        )
        _, policy = self._rest.request_json("GET", f"{base}:getIamPolicy")
        bindings = list(policy.get("bindings", []))
        for binding in bindings:
            if (
                isinstance(binding, dict)
                and binding.get("role") == "roles/run.invoker"
                and "allUsers" in binding.get("members", [])
            ):
                return

        updated = False
        for binding in bindings:
            if isinstance(binding, dict) and binding.get("role") == "roles/run.invoker":
                members = list(binding.get("members", []))
                members.append("allUsers")
                binding["members"] = members
                updated = True
                break
        if not updated:
            bindings.append({"role": "roles/run.invoker", "members": ["allUsers"]})

        new_policy: dict[str, Any] = {"bindings": bindings}
        if "etag" in policy:
            new_policy["etag"] = policy["etag"]
        if "version" in policy:
            new_policy["version"] = policy["version"]

        self._rest.request_json(
            "POST",
            f"{base}:setIamPolicy",
            json_body={"policy": new_policy},
        )

    def ensure_firebase_authorized_domains(
        self, project_id: str, urls_or_domains: list[str]
    ) -> tuple[list[str], list[str], str | None]:
        """Add all Cloud Run / custom hostnames to Firebase Auth authorizedDomains.

        Returns (added_domains, all_target_hostnames, warning_message).
        """
        hostnames = extract_hostnames(urls_or_domains)
        if not hostnames:
            return (
                [],
                [],
                f"Could not parse any hostname from URLs: {urls_or_domains!r}.",
            )

        url = (
            f"https://identitytoolkit.googleapis.com/admin/v2/projects/"
            f"{project_id}/config"
        )
        try:
            _, cfg = self._rest.request_json(
                "GET", url, retry_without_quota_header=True
            )
            raw_existing = cfg.get("authorizedDomains")
            if isinstance(raw_existing, list) and raw_existing:
                domains = [str(d).strip() for d in raw_existing if str(d).strip()]
            else:
                domains = [
                    "localhost",
                    f"{project_id}.firebaseapp.com",
                    f"{project_id}.web.app",
                ]

            existing_lower = {d.lower() for d in domains}
            added: list[str] = []
            for host in hostnames:
                if host not in existing_lower:
                    domains.append(host)
                    existing_lower.add(host)
                    added.append(host)

            if not added:
                return [], hostnames, None

            self._rest.request_json(
                "PATCH",
                url,
                params={"updateMask": "authorizedDomains"},
                json_body={"authorizedDomains": domains},
                retry_without_quota_header=True,
            )
            return added, hostnames, None
        except RestApiError as exc:
            console_url = (
                "https://console.firebase.google.com/project/"
                f"{project_id}/authentication/settings"
            )
            joined = ", ".join(hostnames)
            return (
                [],
                hostnames,
                f"Could not automatically add '{joined}' to Firebase Auth "
                f"authorized domains ({exc}). Add manually at {console_url}",
            )

    def ensure_firebase_authorized_domain(
        self, project_id: str, service_url: str
    ) -> tuple[bool, str | None]:
        """Add a single Cloud Run URL hostname to Firebase Auth authorizedDomains."""
        added, _, warning = self.ensure_firebase_authorized_domains(
            project_id, [service_url]
        )
        return bool(added), warning

    def deploy(self, config: PhotosphereConfig, options: DeployOptions) -> DeployResult:
        """Run the full idempotent Cloud Run deployment workflow."""
        project_id = config.gcp.project_id
        firebase_project_id = config.firebase.project_id or project_id
        region = validate_cloud_run_region(options.region)
        service_name = validate_service_name(options.service_name)
        normalized_options = DeployOptions(
            image=options.image,
            service_name=service_name,
            region=region,
            memory=options.memory,
            cpu=options.cpu,
            min_instances=options.min_instances,
            max_instances=options.max_instances,
            timeout_seconds=options.timeout_seconds,
            media_cache_max_bytes=options.media_cache_max_bytes,
            max_video_cache_bytes=options.max_video_cache_bytes,
            session_secret=options.session_secret,
            rotate_session_secret=options.rotate_session_secret,
            allow_unauthenticated=options.allow_unauthenticated,
            configure_auth_domain=options.configure_auth_domain,
            extra_auth_domains=options.extra_auth_domains,
        )

        self.enable_cloud_run_api(project_id)
        existing = self.get_existing_service(project_id, region, service_name)
        session_secret, reused = resolve_session_secret(existing, normalized_options)
        payload = build_service_payload(config, normalized_options, session_secret)
        service_urls = self.upsert_service(
            project_id,
            region,
            service_name,
            payload,
            exists=existing is not None,
        )
        service_url = service_urls[0]

        if normalized_options.allow_unauthenticated:
            self.ensure_public_invoker(project_id, region, service_name)

        warnings: list[str] = []
        added_domains: list[str] = []
        target_domains: list[str] = []
        if normalized_options.configure_auth_domain:
            added_domains, target_domains, warning = (
                self.ensure_firebase_authorized_domains(
                    firebase_project_id,
                    [*service_urls, *normalized_options.extra_auth_domains],
                )
            )
            if warning:
                warnings.append(warning)

        return DeployResult(
            project_id=project_id,
            region=region,
            service_name=service_name,
            image=normalized_options.image,
            service_url=service_url,
            created=existing is None,
            session_secret_reused=reused,
            auth_domain_added=bool(added_domains),
            service_urls=service_urls,
            authorized_domains=target_domains if not warnings else [],
            warnings=warnings,
        )
