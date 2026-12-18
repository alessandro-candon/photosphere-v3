"""Headless model cache inspection and pre-download helpers."""

from __future__ import annotations

from collections.abc import Sequence
from pathlib import Path

from pydantic import BaseModel

from photosphere.ai.protocol import configure_hf_cache_env
from photosphere.config import PhotosphereSettings


class CachedModelsStatus(BaseModel):
    """Presence summary of local Moondream2 and Opus-MT caches."""

    moondream2: bool
    moondream2_tokenizer: bool
    moondream2_modules: bool
    opus_mt_models: list[str]


class PrefetchSummary(BaseModel):
    """Structured outcome of prefetch_all_models()."""

    models_dir: str
    vision: bool
    languages: list[str]
    cached_models: CachedModelsStatus


def inspect_cached_models(models_dir: Path) -> CachedModelsStatus:
    """Inspect local Hugging Face and Opus-MT model caches under models_dir."""
    from photosphere.ai.moondream2 import (
        moondream2_snapshot_dir,
        moondream2_tokenizer_snapshot_dir,
    )

    hf_dir = models_dir / "huggingface"
    opus_mt_dir = models_dir / "opus_mt"
    opus_mt_models = (
        sorted(
            p.name
            for p in opus_mt_dir.iterdir()
            if p.is_dir() and p.name.startswith("models--Helsinki-NLP--")
        )
        if opus_mt_dir.exists()
        else []
    )
    model_snap = moondream2_snapshot_dir(models_dir)
    tok_snap = moondream2_tokenizer_snapshot_dir(models_dir)
    return CachedModelsStatus(
        moondream2=(model_snap / "config.json").is_file()
        and any(model_snap.glob("*.safetensors")),
        moondream2_tokenizer=(tok_snap / "tokenizer.json").is_file(),
        moondream2_modules=(hf_dir / "modules" / "transformers_modules").exists(),
        opus_mt_models=opus_mt_models,
    )


def prefetch_all_models(
    *,
    models_dir: Path | None = None,
    langs: Sequence[str] = ("it",),
    include_vision: bool = True,
    include_translate: bool = True,
    device: str = "cpu",
) -> PrefetchSummary:
    """Pre-download Moondream2 and Opus-MT models into the shared models directory."""
    from photosphere.ai.moondream2 import Moondream2Provider
    from photosphere.ai.translator import OpusMTTranslator

    target_models_dir = (
        models_dir if models_dir is not None else PhotosphereSettings().models_dir
    )
    target_models_dir.mkdir(parents=True, exist_ok=True)
    configure_hf_cache_env(target_models_dir / "huggingface", offline=False)

    vision_downloaded = False
    languages_downloaded: list[str] = []

    if include_vision:
        provider = Moondream2Provider(
            device=device.lower(),
            cache_dir=target_models_dir,
            offline=False,
        )
        provider.prefetch()
        vision_downloaded = True

    if include_translate:
        translator = OpusMTTranslator(
            target_models_dir / "opus_mt",
            device=device.lower(),
            offline=False,
        )
        for lang in langs:
            normalized = lang.strip().lower()
            if not normalized or normalized == "en":
                continue
            translator.prefetch(normalized)
            languages_downloaded.append(normalized)

    return PrefetchSummary(
        models_dir=str(target_models_dir),
        vision=vision_downloaded,
        languages=languages_downloaded,
        cached_models=inspect_cached_models(target_models_dir),
    )
