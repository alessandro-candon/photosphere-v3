"""Click CLI command for `photosphere deploy`."""

from __future__ import annotations

import dataclasses
import json
from typing import Any

import click

from photosphere.cli_context import get_cli_context
from photosphere.config import ConfigFileError, resolve_photosphere_config_path

_MIB = 1024 * 1024


def _render_deploy_result(result: Any) -> None:
    action = "Created" if result.created else "Updated"
    click.echo(f"{action} Cloud Run service '{result.service_name}'")
    click.echo(f"  URL:            {result.service_url}")
    for alt_url in result.service_urls[1:]:
        click.echo(f"  Alt URL:        {alt_url}")
    click.echo(f"  Image:          {result.image}")
    secret_status = "reused existing" if result.session_secret_reused else "set new"
    click.echo(f"  Session secret: {secret_status}")
    if result.auth_domain_added:
        domains_str = ", ".join(result.authorized_domains) or "Cloud Run hostname"
        click.echo(f"  Firebase Auth:  whitelisted authorized domains ({domains_str})")
    elif result.authorized_domains:
        domains_str = ", ".join(result.authorized_domains)
        click.echo(
            f"  Firebase Auth:  authorized domains already present ({domains_str})"
        )
    for warning in result.warnings:
        click.echo(f"Warning: {warning}", err=True)


@click.command("deploy")
@click.option(
    "--image",
    default=None,
    envvar="PHOTOSPHERE_SSR_IMAGE",
    help="Published container image URI for Photosphere SSR.",
)
@click.option(
    "--service-name",
    default="photosphere-ssr",
    show_default=True,
    help="Cloud Run service name.",
)
@click.option(
    "--region",
    default=None,
    help="Cloud Run region (defaults to gcp.location from photosphere.config.json).",
)
@click.option(
    "--memory",
    default="1Gi",
    show_default=True,
    help="Cloud Run container memory limit (e.g. 512Mi, 1Gi, 2Gi).",
)
@click.option(
    "--cpu",
    default="1",
    show_default=True,
    help="Cloud Run container CPU limit (e.g. 1, 2).",
)
@click.option(
    "--min-instances",
    type=click.IntRange(min=0),
    default=0,
    show_default=True,
    help="Minimum Cloud Run instances (0 enables scale-to-zero).",
)
@click.option(
    "--max-instances",
    type=click.IntRange(min=1),
    default=1,
    show_default=True,
    help="Maximum Cloud Run instances (1 keeps in-memory DB cache coherent).",
)
@click.option(
    "--timeout",
    "timeout_seconds",
    type=click.IntRange(min=10, max=3600),
    default=300,
    show_default=True,
    help="Cloud Run request timeout in seconds.",
)
@click.option(
    "--media-cache-mb",
    type=click.IntRange(min=0),
    default=128,
    show_default=True,
    help="Max ephemeral /tmp LRU media cache size in MiB (0 disables caching).",
)
@click.option(
    "--max-video-cache-mb",
    type=click.IntRange(min=0),
    default=0,
    show_default=True,
    help="Max cacheable video size in MiB (0 streams videos directly from GCS).",
)
@click.option(
    "--session-secret",
    default=None,
    help=(
        "Explicit PHOTOSPHERE_SESSION_SECRET "
        "(defaults to reusing existing or generating)."
    ),
)
@click.option(
    "--rotate-session-secret",
    is_flag=True,
    help=(
        "Generate a new PHOTOSPHERE_SESSION_SECRET instead of reusing the existing one."
    ),
)
@click.option(
    "--auth-domain",
    "extra_auth_domains",
    multiple=True,
    help=(
        "Extra hostname to whitelist in Firebase Auth authorized domains "
        "(repeatable, e.g. --auth-domain photos.example.com)."
    ),
)
@click.option(
    "--skip-auth-domain",
    is_flag=True,
    help=(
        "Skip adding the Cloud Run *.run.app hostnames "
        "to Firebase Auth authorized domains."
    ),
)
@click.option(
    "--dry-run",
    is_flag=True,
    help="Print the resolved Cloud Run service specification without calling GCP APIs.",
)
@click.option(
    "--json",
    "as_json",
    is_flag=True,
    help="Output deployment result as machine-readable JSON.",
)
@click.pass_context
def deploy_command(
    ctx: click.Context,
    image: str | None,
    service_name: str,
    region: str | None,
    memory: str,
    cpu: str,
    min_instances: int,
    max_instances: int,
    timeout_seconds: int,
    media_cache_mb: int,
    max_video_cache_mb: int,
    session_secret: str | None,
    rotate_session_secret: bool,
    extra_auth_domains: tuple[str, ...],
    skip_auth_domain: bool,
    dry_run: bool,
    as_json: bool,
) -> None:
    """Deploy the published Photosphere SSR Docker image to Google Cloud Run."""
    from photosphere.deploy.deployer import (
        DEFAULT_SSR_IMAGE,
        CloudRunDeployer,
        DeployError,
        DeployOptions,
        build_service_payload,
        validate_cloud_run_region,
        validate_service_name,
    )
    from photosphere.models.config import load_and_validate_config
    from photosphere.storage.gcs_client import StorageSyncError
    from photosphere.storage.rest_client import GoogleRestClient, RestApiError

    cli_ctx = get_cli_context(ctx)

    if min_instances > max_instances:
        raise click.ClickException(
            "--min-instances cannot be greater than --max-instances."
        )

    try:
        config_path = resolve_photosphere_config_path(
            cli_ctx.config_path, profile=cli_ctx.profile
        )
        if config_path is None:
            raise click.ClickException(
                "Missing photosphere.config.json for the active profile. "
                "Run `photosphere init` first or pass --config-file."
            )
        config = load_and_validate_config(config_path)
        resolved_region = validate_cloud_run_region(region or config.gcp.location)
        resolved_service = validate_service_name(service_name)
    except (ConfigFileError, DeployError) as exc:
        raise click.ClickException(str(exc)) from exc

    resolved_image = (image if image is not None else DEFAULT_SSR_IMAGE).strip()
    options = DeployOptions(
        image=resolved_image,
        service_name=resolved_service,
        region=resolved_region,
        memory=memory.strip(),
        cpu=cpu.strip(),
        min_instances=min_instances,
        max_instances=max_instances,
        timeout_seconds=timeout_seconds,
        media_cache_max_bytes=media_cache_mb * _MIB,
        max_video_cache_bytes=max_video_cache_mb * _MIB,
        session_secret=session_secret,
        rotate_session_secret=rotate_session_secret,
        allow_unauthenticated=True,
        configure_auth_domain=not skip_auth_domain,
        extra_auth_domains=extra_auth_domains,
    )

    if dry_run:
        preview = build_service_payload(config, options, "<redacted-session-secret>")
        click.echo(
            json.dumps(
                {
                    "project_id": config.gcp.project_id,
                    "region": resolved_region,
                    "service_name": resolved_service,
                    "config_path": str(config_path),
                    "service": preview,
                },
                indent=2,
            )
        )
        return

    if not as_json:
        click.echo(
            f"Deploying {options.image} to Cloud Run service '{resolved_service}' "
            f"in {config.gcp.project_id}/{resolved_region}..."
        )
    try:
        rest = GoogleRestClient(
            config.gcp.project_id, credentials_path=cli_ctx.credentials_path
        )
        deployer = CloudRunDeployer(rest)
        result = deployer.deploy(config, options)
    except (ConfigFileError, DeployError, RestApiError, StorageSyncError) as exc:
        raise click.ClickException(f"Cloud Run deploy failed: {exc}") from exc

    if as_json:
        click.echo(json.dumps(dataclasses.asdict(result), indent=2))
        return

    _render_deploy_result(result)
