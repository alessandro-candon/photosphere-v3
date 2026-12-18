"""Click commands for version, profiles, doctor, and prefetch-models."""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

import click

from photosphere import __version__
from photosphere.cli_context import get_cli_context
from photosphere.config import discover_profiles


@click.command("version")
def version_command() -> None:
    """Print the installed Photosphere CLI version."""
    click.echo(f"photosphere {__version__}")


@click.command("profiles")
@click.option(
    "--json",
    "as_json",
    is_flag=True,
    help="Output discovered profiles as machine-readable JSON.",
)
@click.pass_context
def profiles_command(ctx: click.Context, as_json: bool) -> None:
    """List available Photosphere CLI profiles."""
    active_profile = get_cli_context(ctx).profile
    discovered = discover_profiles()

    if as_json:
        payload = {
            "active_profile": active_profile,
            "profiles": [
                {
                    "name": item.name,
                    "display_name": item.display_name,
                    "active": item.name == active_profile,
                    "gcp_project_id": item.gcp_project_id,
                    "status": item.status,
                    "config_path": str(item.config_path) if item.config_path else None,
                    "error": item.error,
                }
                for item in discovered
            ],
        }
        click.echo(json.dumps(payload, indent=2))
        return

    if not discovered:
        click.echo("No profiles found. Run `photosphere init` to create one.")
        return

    from rich.console import Console
    from rich.table import Table

    table = Table(title="Photosphere Profiles")
    table.add_column("Profile", style="cyan", no_wrap=True)
    table.add_column("Active", justify="center")
    table.add_column("GCP Project")
    table.add_column("Status")
    table.add_column("Config Path")

    status_styles = {
        "ok": "[green]ok[/green]",
        "missing_config": "[yellow]missing config[/yellow]",
        "invalid_config": "[red]invalid config[/red]",
    }
    for item in discovered:
        status_label = status_styles.get(item.status, item.status)
        if item.error and item.status == "invalid_config":
            status_label = f"{status_label} ({item.error})"
        table.add_row(
            item.display_name,
            "*" if item.name == active_profile else "",
            item.gcp_project_id or "-",
            status_label,
            str(item.config_path) if item.config_path else "-",
        )

    Console(file=sys.stdout).print(table)


@click.command("prefetch-models")
@click.option(
    "--models-dir",
    type=click.Path(file_okay=False, path_type=Path),
    default=None,
    help=(
        "Target models cache directory "
        "(defaults to PHOTOSPHERE_MODELS_DIR or ~/.photosphere/cache)."
    ),
)
@click.option(
    "--lang",
    "langs",
    multiple=True,
    default=("it",),
    show_default=True,
    help="Target language code(s) for Opus-MT translation models (repeatable).",
)
@click.option(
    "--no-vision",
    is_flag=True,
    help="Skip downloading Moondream2 vision weights, tokenizer, and modules.",
)
@click.option(
    "--no-translate",
    is_flag=True,
    help="Skip downloading Helsinki-NLP Opus-MT translation models.",
)
@click.option(
    "--device",
    type=click.Choice(["auto", "cuda", "mps", "cpu"], case_sensitive=False),
    default="cpu",
    show_default=True,
    help="Compute device used while verifying downloaded weights.",
)
def prefetch_models_command(
    models_dir: Path | None,
    langs: tuple[str, ...],
    no_vision: bool,
    no_translate: bool,
    device: str,
) -> None:
    """Pre-download Moondream2 and Opus-MT models into the shared models directory."""
    from photosphere.ai.prefetch import prefetch_all_models
    from photosphere.ai.protocol import AINotConfiguredError

    try:
        summary = prefetch_all_models(
            models_dir=models_dir,
            langs=langs,
            include_vision=not no_vision,
            include_translate=not no_translate,
            device=device,
        )
    except AINotConfiguredError as exc:
        raise click.ClickException(str(exc)) from exc

    click.echo(json.dumps(summary.model_dump(), indent=2))


def _render_doctor_table(report: dict[str, Any]) -> None:
    """Render the doctor diagnostic report as a Rich table on stdout."""
    from rich.console import Console
    from rich.table import Table

    table = Table(title="Photosphere Doctor")
    table.add_column("Check", style="cyan", no_wrap=True)
    table.add_column("Value")

    cached = report.get("cached_models")
    if isinstance(cached, dict):
        opus_mt = cached.get("opus_mt_models") or []
        cached_summary = (
            f"moondream2={'yes' if cached.get('moondream2') else 'no'}, "
            f"tokenizer={'yes' if cached.get('moondream2_tokenizer') else 'no'}, "
            f"modules={'yes' if cached.get('moondream2_modules') else 'no'}, "
            f"opus_mt={len(opus_mt)}"
        )
    else:
        cached_summary = "-"

    rows: list[tuple[str, str]] = [
        ("Profile", str(report.get("profile") or "-")),
        ("Config Path", str(report.get("config_path") or "-")),
        ("GCP Project", str(report.get("gcp_project_id") or "-")),
        ("Media Bucket", str(report.get("media_bucket") or "-")),
        ("Data Bucket", str(report.get("data_bucket") or "-")),
        ("Cache Dir", str(report.get("cache_dir") or "-")),
        ("Skipped Dir", str(report.get("skipped_dir") or "-")),
        ("Models Dir", str(report.get("models_dir") or "-")),
        ("Credentials", str(report.get("credentials_source") or "-")),
        ("Compute Device", str(report.get("compute_device") or "-")),
        ("AI Offline", "yes" if report.get("ai_offline") else "no"),
        ("Cached Models", cached_summary),
        ("PyAV", str(report.get("av_version") or "missing")),
        ("pillow-heif", str(report.get("pillow_heif_version") or "missing")),
    ]
    for label, value in rows:
        table.add_row(label, value)

    errors = report.get("errors") or []
    if errors:
        table.add_row("Errors", "[red]" + "\n".join(str(e) for e in errors) + "[/red]")
    else:
        table.add_row("Errors", "[green]none[/green]")

    Console(file=sys.stdout).print(table)


@click.command("doctor")
@click.option(
    "--json",
    "as_json",
    is_flag=True,
    help="Output diagnostic report as machine-readable JSON.",
)
@click.pass_context
def doctor_command(ctx: click.Context, as_json: bool) -> None:
    """Diagnose config, GCP credentials, media libraries, and compute device."""
    from photosphere.doctor import run_doctor

    cli_ctx = get_cli_context(ctx)
    report = run_doctor(
        profile=cli_ctx.profile,
        config_path=cli_ctx.config_path,
        credentials_path=cli_ctx.credentials_path,
    )
    payload = report.model_dump()
    if as_json:
        click.echo(json.dumps(payload, indent=2))
    else:
        _render_doctor_table(payload)
    if report.errors:
        raise SystemExit(1)
