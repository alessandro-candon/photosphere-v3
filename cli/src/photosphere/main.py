"""Photosphere v3 Click CLI entrypoint."""

from __future__ import annotations

import logging
import sys
from pathlib import Path

import click

from photosphere.cli_context import CliContext, confirm_active_profile
from photosphere.commands.pipeline import (
    annotate_command,
    ingest_command,
    reconcile_deletions_command,
    translate_command,
    verify_db_command,
)
from photosphere.commands.system import (
    doctor_command,
    prefetch_models_command,
    profiles_command,
    version_command,
)
from photosphere.config import DEFAULT_PROFILE, normalize_profile_name
from photosphere.deploy.command import deploy_command
from photosphere.init.command import init_command

_SKIP_PROFILE_PROMPT_COMMANDS = {"version", "prefetch-models", "profiles", "init"}


def _configure_logging(*, verbose: bool = False) -> None:
    import structlog

    from photosphere.progress import tqdm_logger_factory

    level = logging.DEBUG if verbose else logging.INFO
    structlog.configure(
        wrapper_class=structlog.make_filtering_bound_logger(level),
        logger_factory=tqdm_logger_factory(file=sys.__stderr__),
        processors=[
            structlog.processors.TimeStamper(fmt="iso"),
            structlog.processors.add_log_level,
            structlog.processors.JSONRenderer(),
        ],
    )


@click.group()
@click.option(
    "--profile",
    default=DEFAULT_PROFILE,
    envvar="PHOTOSPHERE_PROFILE",
    show_default=True,
    help="Profile name for isolated config, thumbnails, checkpoints, and DB snapshots.",
)
@click.option(
    "-y",
    "--yes",
    "assume_yes",
    is_flag=True,
    help="Auto-confirm the active profile prompt.",
)
@click.option(
    "--config-file",
    type=click.Path(dir_okay=False, path_type=Path),
    default=None,
    help="Path to photosphere.config.json (overrides default discovery).",
)
@click.option(
    "--creds",
    type=click.Path(dir_okay=False, path_type=Path),
    default=None,
    help="Path to GCP service-account or authorized-user JSON credentials.",
)
@click.option(
    "-v",
    "--verbose",
    is_flag=True,
    help="Enable debug logging.",
)
@click.option(
    "--no-progress",
    is_flag=True,
    help="Disable tqdm progress bars on stderr.",
)
@click.pass_context
def cli(
    ctx: click.Context,
    profile: str,
    assume_yes: bool,
    config_file: Path | None,
    creds: Path | None,
    verbose: bool,
    no_progress: bool,
) -> None:
    """Photosphere v3 CLI for project bootstrap, media ingestion, AI, and DB checks."""
    _configure_logging(verbose=verbose)
    try:
        normalized_profile = normalize_profile_name(profile)
    except ValueError as exc:
        raise click.BadParameter(str(exc), param_hint="'--profile'") from exc

    cli_ctx = CliContext(
        profile=normalized_profile,
        assume_yes=assume_yes,
        config_path=config_file,
        credentials_path=creds,
        show_progress=not no_progress,
    )
    ctx.obj = cli_ctx

    subcommand = ctx.invoked_subcommand
    if subcommand is not None and subcommand not in _SKIP_PROFILE_PROMPT_COMMANDS:
        confirm_active_profile(cli_ctx)


cli.add_command(init_command, name="init")
cli.add_command(deploy_command, name="deploy")
cli.add_command(version_command, name="version")
cli.add_command(profiles_command, name="profiles")
cli.add_command(doctor_command, name="doctor")
cli.add_command(prefetch_models_command, name="prefetch-models")
cli.add_command(ingest_command, name="ingest")
cli.add_command(annotate_command, name="annotate")
cli.add_command(translate_command, name="translate")
cli.add_command(verify_db_command, name="verify-db")
cli.add_command(reconcile_deletions_command, name="reconcile-deletions")
