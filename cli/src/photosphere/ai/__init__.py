"""Modular AI provider contracts and Opus-MT translation."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from photosphere.ai.moondream2 import Moondream2Provider
    from photosphere.ai.normalize import (
        normalize_caption,
        normalize_tags,
        parse_tags_response,
    )
    from photosphere.ai.prefetch import (
        CachedModelsStatus,
        PrefetchSummary,
        inspect_cached_models,
        prefetch_all_models,
    )
    from photosphere.ai.protocol import (
        AIInferenceError,
        AINotConfiguredError,
        AIProvider,
        MediaAnnotation,
        configure_hf_cache_env,
        load_optional_ai_provider,
        resolve_device,
        resolve_dtype,
    )
    from photosphere.ai.translator import OpusMTTranslator, translate_text

__all__ = [
    "AIInferenceError",
    "AINotConfiguredError",
    "AIProvider",
    "CachedModelsStatus",
    "MediaAnnotation",
    "Moondream2Provider",
    "OpusMTTranslator",
    "PrefetchSummary",
    "configure_hf_cache_env",
    "inspect_cached_models",
    "load_optional_ai_provider",
    "normalize_caption",
    "normalize_tags",
    "parse_tags_response",
    "prefetch_all_models",
    "resolve_device",
    "resolve_dtype",
    "translate_text",
]

_LAZY_IMPORTS: dict[str, tuple[str, str]] = {
    "AIInferenceError": ("photosphere.ai.protocol", "AIInferenceError"),
    "AINotConfiguredError": ("photosphere.ai.protocol", "AINotConfiguredError"),
    "AIProvider": ("photosphere.ai.protocol", "AIProvider"),
    "CachedModelsStatus": ("photosphere.ai.prefetch", "CachedModelsStatus"),
    "MediaAnnotation": ("photosphere.ai.protocol", "MediaAnnotation"),
    "Moondream2Provider": ("photosphere.ai.moondream2", "Moondream2Provider"),
    "OpusMTTranslator": ("photosphere.ai.translator", "OpusMTTranslator"),
    "PrefetchSummary": ("photosphere.ai.prefetch", "PrefetchSummary"),
    "configure_hf_cache_env": ("photosphere.ai.protocol", "configure_hf_cache_env"),
    "inspect_cached_models": ("photosphere.ai.prefetch", "inspect_cached_models"),
    "load_optional_ai_provider": (
        "photosphere.ai.protocol",
        "load_optional_ai_provider",
    ),
    "normalize_caption": ("photosphere.ai.normalize", "normalize_caption"),
    "normalize_tags": ("photosphere.ai.normalize", "normalize_tags"),
    "parse_tags_response": ("photosphere.ai.normalize", "parse_tags_response"),
    "prefetch_all_models": ("photosphere.ai.prefetch", "prefetch_all_models"),
    "resolve_device": ("photosphere.ai.protocol", "resolve_device"),
    "resolve_dtype": ("photosphere.ai.protocol", "resolve_dtype"),
    "translate_text": ("photosphere.ai.translator", "translate_text"),
}


def __getattr__(name: str) -> Any:
    target = _LAZY_IMPORTS.get(name)
    if target is None:
        raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
    module_name, attr_name = target
    module = __import__(module_name, fromlist=[attr_name])
    return getattr(module, attr_name)
