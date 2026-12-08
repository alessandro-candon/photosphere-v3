"""Click commands for ingest, annotate, translate, verify-db, and reconcile."""

from __future__ import annotations

import json
from pathlib import Path
from typing import cast

import click

from photosphere.cli_context import (
    ai_runtime_options,
    build_ai_overrides,
    build_gcs_client,
    get_cli_context,
    require_settings,
)
from photosphere.config import RoutingMode


@click.command("ingest")
@click.argument(
    "input_dir",
    type=click.Path(exists=True, file_okay=False, path_type=Path),
)
@click.option(
    "--routing-mode",
    type=click.Choice(["chronological", "preserve"], case_sensitive=False),
    default="chronological",
    show_default=True,
    help=(
        "Cloud path layout: chronological (result/YYYY/MM/DD/<file> or "
        "no_datetime/<file>) or preserve (relative path)."
    ),
)
@click.option(
    "--commit-every",
    type=click.IntRange(min=1),
    default=100,
    show_default=True,
    help="Commit media and English label/caption DBs to GCS every N new uploads.",
)
@click.option(
    "--init-db",
    is_flag=True,
    help="Allow initializing empty JSON databases on 404.",
)
@click.option(
    "--no-ai",
    is_flag=True,
    help="Skip AI labeling/captioning during ingestion.",
)
@click.option(
    "--dry-run",
    is_flag=True,
    help=(
        "Preview planned GCS keys and collisions without uploading, "
        "moving files, or running AI."
    ),
)
@click.option(
    "--preview-ai",
    is_flag=True,
    help="Run AI tagging/captioning during --dry-run and show results in JSON output.",
)
@ai_runtime_options
@click.pass_context
def ingest_command(
    ctx: click.Context,
    input_dir: Path,
    routing_mode: str,
    commit_every: int,
    init_db: bool,
    no_ai: bool,
    device: str | None,
    ai_provider: str | None,
    ai_api_url: str | None,
    dry_run: bool,
    preview_ai: bool,
    offline: bool,
) -> None:
    """Scan INPUT_DIR, isolate skipped/ duplicates, and sync to GCS."""
    from photosphere.ai.protocol import AINotConfiguredError
    from photosphere.pipeline.ingest import IngestPipeline
    from photosphere.storage.checkpoint import CheckpointModeMismatchError
    from photosphere.storage.gcs_client import StorageSyncError

    overrides = build_ai_overrides(
        device=device,
        ai_provider=ai_provider,
        ai_api_url=ai_api_url,
        offline=offline,
    )
    settings = require_settings(ctx, **overrides)
    gcs_client = build_gcs_client(ctx, settings)
    pipeline = IngestPipeline(settings, gcs_client)
    show_progress = get_cli_context(ctx).show_progress
    try:
        summary = pipeline.run(
            input_dir,
            routing_mode=cast(RoutingMode, routing_mode.lower()),
            commit_every=commit_every,
            init_db=init_db,
            no_ai=no_ai,
            dry_run=dry_run,
            preview_ai=preview_ai,
            show_progress=show_progress,
        )
    except (CheckpointModeMismatchError, AINotConfiguredError, StorageSyncError) as exc:
        raise click.ClickException(str(exc)) from exc
    click.echo(json.dumps(summary.model_dump(), indent=2))


@click.command("annotate")
@click.option(
    "--local-media-dir",
    type=click.Path(exists=True, file_okay=False, path_type=Path),
    default=None,
    help="Local media directory to read original photos before falling back to GCS.",
)
@click.option(
    "--use-source-bucket",
    is_flag=True,
    help=(
        "Download original photos from the Archive media bucket instead of "
        "thumbnails when local originals are absent (incurs Archive retrieval cost)."
    ),
)
@click.option(
    "--include-partial",
    is_flag=True,
    help="Also annotate records missing only tags or only a caption.",
)
@click.option(
    "--commit-every",
    type=click.IntRange(min=1),
    default=100,
    show_default=True,
    help="Commit media and English label/caption DBs to GCS every N updates.",
)
@click.option(
    "--limit",
    type=click.IntRange(min=1),
    default=None,
    help="Maximum number of unannotated records to process in this run.",
)
@click.option(
    "--dry-run",
    is_flag=True,
    help="Count unannotated candidate records without running AI or modifying GCS.",
)
@ai_runtime_options
@click.pass_context
def annotate_command(
    ctx: click.Context,
    local_media_dir: Path | None,
    use_source_bucket: bool,
    include_partial: bool,
    commit_every: int,
    limit: int | None,
    device: str | None,
    ai_provider: str | None,
    ai_api_url: str | None,
    dry_run: bool,
    offline: bool,
) -> None:
    """Backfill AI tags and captions onto unannotated media records in GCS."""
    from photosphere.ai.protocol import AINotConfiguredError
    from photosphere.pipeline.annotate import AnnotatePipeline
    from photosphere.storage.gcs_client import StorageSyncError

    overrides = build_ai_overrides(
        device=device,
        ai_provider=ai_provider,
        ai_api_url=ai_api_url,
        offline=offline,
    )
    settings = require_settings(ctx, **overrides)
    gcs_client = build_gcs_client(ctx, settings)
    pipeline = AnnotatePipeline(settings, gcs_client)
    show_progress = get_cli_context(ctx).show_progress
    try:
        summary = pipeline.run(
            local_media_dir=local_media_dir,
            use_source_bucket=use_source_bucket,
            include_partial=include_partial,
            commit_every=commit_every,
            limit=limit,
            dry_run=dry_run,
            show_progress=show_progress,
        )
    except (AINotConfiguredError, StorageSyncError) as exc:
        raise click.ClickException(str(exc)) from exc
    click.echo(json.dumps(summary.model_dump(), indent=2))


@click.command("translate")
@click.option(
    "--target-lang",
    required=True,
    help="Target language code (e.g. it, es, fr).",
)
@click.option(
    "--offline",
    is_flag=True,
    help=(
        "Load translation models strictly from local cache "
        "without contacting huggingface.co."
    ),
)
@click.option(
    "--json",
    "as_json",
    is_flag=True,
    help="Output translation summary as machine-readable JSON.",
)
@click.pass_context
def translate_command(
    ctx: click.Context, target_lang: str, offline: bool, as_json: bool
) -> None:
    """Translate missing en_ label/caption dictionary entries into TARGET_LANG."""
    from photosphere.ai.protocol import AINotConfiguredError
    from photosphere.models.database import CAPTIONS_DB_SUFFIX, LABELS_DB_SUFFIX
    from photosphere.pipeline.common import sync_target_language_dictionaries
    from photosphere.storage.gcs_client import StorageSyncError

    normalized_lang = target_lang.strip().lower()
    if not normalized_lang:
        raise click.BadParameter(
            "Target language code must be non-empty.", param_hint="'--target-lang'"
        )

    overrides: dict[str, object] = {"target_lang": normalized_lang}
    if offline:
        overrides["ai_offline"] = True
    settings = require_settings(ctx, **overrides)
    gcs_client = build_gcs_client(ctx, settings)
    show_progress = get_cli_context(ctx).show_progress

    try:
        summary = sync_target_language_dictionaries(
            gcs_client,
            settings,
            target_lang=normalized_lang,
            verify_bucket_classes=True,
            show_progress=show_progress,
        )
    except (AINotConfiguredError, StorageSyncError) as exc:
        raise click.ClickException(str(exc)) from exc
    except ValueError as exc:
        raise click.BadParameter(str(exc), param_hint="'--target-lang'") from exc

    if as_json:
        click.echo(json.dumps(summary.model_dump(), indent=2))
        return

    click.echo(
        f"{summary.target_lang}_{LABELS_DB_SUFFIX}: "
        f"translated {summary.labels_translated} new entries"
    )
    click.echo(
        f"{summary.target_lang}_{CAPTIONS_DB_SUFFIX}: "
        f"translated {summary.captions_translated} new entries"
    )


@click.command("verify-db")
@click.option(
    "--lang",
    default="en",
    show_default=True,
    help="Language dictionary prefix to check.",
)
@click.pass_context
def verify_db_command(ctx: click.Context, lang: str) -> None:
    """Download and validate all four JSON databases from the Standard bucket."""
    from photosphere.pipeline.verify import verify_remote_databases
    from photosphere.storage.gcs_client import StorageSyncError

    settings = require_settings(ctx)
    gcs_client = build_gcs_client(ctx, settings)
    try:
        summary = verify_remote_databases(gcs_client, settings, lang=lang)
    except StorageSyncError as exc:
        raise click.ClickException(str(exc)) from exc
    click.echo(json.dumps(summary.model_dump(), indent=2))


@click.command("reconcile-deletions")
@click.option(
    "--dry-run",
    is_flag=True,
    help="Preview planned GCS blob and database deletions without modifying GCS.",
)
@click.pass_context
def reconcile_deletions_command(ctx: click.Context, dry_run: bool) -> None:
    """Reconcile photosphere_deleted.json by pruning marked media from GCS."""
    from photosphere.pipeline.reconcile import ReconcileDeletionsPipeline
    from photosphere.storage.gcs_client import StorageSyncError

    settings = require_settings(ctx)
    gcs_client = build_gcs_client(ctx, settings)
    pipeline = ReconcileDeletionsPipeline(settings, gcs_client)
    show_progress = get_cli_context(ctx).show_progress
    try:
        summary = pipeline.run(dry_run=dry_run, show_progress=show_progress)
    except StorageSyncError as exc:
        raise click.ClickException(str(exc)) from exc
    click.echo(json.dumps(summary.model_dump(), indent=2))
