"""Shared Click context, option decorators, and runtime builders."""

from __future__ import annotations

import sys
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path
from typing import TYPE_CHECKING, Any, TypeVar

import click

from photosphere.config import (
    DEFAULT_PROFILE,
    ConfigFileError,
    PhotosphereSettings,
    normalize_profile_name,
    profile_display_name,
)

if TYPE_CHECKING:
    from photosphere.storage.gcs_client import GCSStorageClient

_F = TypeVar("_F", bound=Callable[..., Any])


@dataclass(slots=True)
class CliContext:
    """Typed global CLI state propagated via click.Context.obj."""

    profile: str = DEFAULT_PROFILE
    assume_yes: bool = False
    config_path: Path | None = None
    credentials_path: Path | None = None
    show_progress: bool = True


def is_interactive_tty() -> bool:
    """Return True when stdin is attached to an interactive terminal."""
    return sys.stdin.isatty()


def get_cli_context(ctx: click.Context | None) -> CliContext:
    """Extract typed CliContext from a Click context (with safe defaults)."""
    if ctx is None or ctx.obj is None:
        return CliContext()
    if isinstance(ctx.obj, CliContext):
        return ctx.obj
    if isinstance(ctx.obj, dict):
        return CliContext(
            profile=normalize_profile_name(ctx.obj.get("profile")),
            assume_yes=bool(ctx.obj.get("assume_yes", False)),
            config_path=ctx.obj.get("config_path"),
            credentials_path=ctx.obj.get("credentials_path"),
            show_progress=bool(ctx.obj.get("show_progress", True)),
        )
    return CliContext()


def confirm_active_profile(cli_ctx: CliContext) -> None:
    """Prompt for confirmation before running against a profile on interactive TTYs."""
    if cli_ctx.assume_yes or not is_interactive_tty():
        return
    display = profile_display_name(cli_ctx.profile)
    if not click.confirm(
        f'Do you want to continue with profile "{display}"?', default=True
    ):
        raise click.Abort()


def require_settings(
    ctx: click.Context | None = None, **overrides: Any
) -> PhotosphereSettings:
    """Load PhotosphereSettings for the active CLI context or raise ClickException."""
    cli_ctx = get_cli_context(ctx)
    try:
        return PhotosphereSettings.require_runtime_config(
            config_path=cli_ctx.config_path,
            profile=cli_ctx.profile,
            **overrides,
        )
    except ConfigFileError as exc:
        raise click.ClickException(str(exc)) from exc


def build_gcs_client(
    ctx: click.Context | None, settings: PhotosphereSettings
) -> GCSStorageClient:
    """Instantiate GCSStorageClient for the active CLI context."""
    from photosphere.storage.gcs_client import GCSStorageClient, StorageSyncError

    cli_ctx = get_cli_context(ctx)
    try:
        return GCSStorageClient(
            project=settings.gcp_project_id,
            credentials_path=cli_ctx.credentials_path,
        )
    except StorageSyncError as exc:
        raise click.ClickException(str(exc)) from exc


def ai_runtime_options(func: _F) -> _F:
    """Attach shared AI runtime Click options to ingest and annotate commands."""
    for decorator in (
        click.option(
            "--offline",
            is_flag=True,
            help=(
                "Load AI and translation models strictly from local cache "
                "without contacting huggingface.co."
            ),
        ),
        click.option(
            "--ai-api-url",
            default=None,
            help=(
                "Base URL for remote Moondream HTTP API "
                "(overrides PHOTOSPHERE_AI_API_URL)."
            ),
        ),
        click.option(
            "--ai-provider",
            type=click.Choice(["local", "remote"], case_sensitive=False),
            default=None,
            help="Vision AI backend: local (MPS/CUDA/CPU) or remote HTTP API.",
        ),
        click.option(
            "--device",
            type=click.Choice(["auto", "cuda", "mps", "cpu"], case_sensitive=False),
            default=None,
            help=(
                "Compute device override for local AI inference (auto, cuda, mps, cpu)."
            ),
        ),
    ):
        func = decorator(func)
    return func


def build_ai_overrides(
    *,
    device: str | None,
    ai_provider: str | None,
    ai_api_url: str | None,
    offline: bool,
) -> dict[str, Any]:
    """Convert optional Click AI flags into PhotosphereSettings override kwargs."""
    overrides: dict[str, Any] = {}
    if device is not None:
        overrides["device"] = device.lower()
    if ai_provider is not None:
        overrides["ai_provider"] = ai_provider.lower()
    if ai_api_url is not None:
        overrides["ai_api_url"] = ai_api_url
    if offline:
        overrides["ai_offline"] = True
    return overrides
