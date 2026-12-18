"""Cloud storage synchronization, REST client, and local crash-safe checkpointing."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from photosphere.storage.checkpoint import CheckpointEntry, CheckpointStore
    from photosphere.storage.gcs_client import (
        BucketClassError,
        GCSStorageClient,
        StorageConflictError,
        StorageSyncError,
    )
    from photosphere.storage.kv_store import KeyValueStore
    from photosphere.storage.rest_client import GoogleRestClient, RestApiError

__all__ = [
    "BucketClassError",
    "CheckpointEntry",
    "CheckpointStore",
    "GCSStorageClient",
    "GoogleRestClient",
    "KeyValueStore",
    "RestApiError",
    "StorageConflictError",
    "StorageSyncError",
]

_LAZY_IMPORTS: dict[str, tuple[str, str]] = {
    "BucketClassError": ("photosphere.storage.gcs_client", "BucketClassError"),
    "CheckpointEntry": ("photosphere.storage.checkpoint", "CheckpointEntry"),
    "CheckpointStore": ("photosphere.storage.checkpoint", "CheckpointStore"),
    "GCSStorageClient": ("photosphere.storage.gcs_client", "GCSStorageClient"),
    "GoogleRestClient": ("photosphere.storage.rest_client", "GoogleRestClient"),
    "KeyValueStore": ("photosphere.storage.kv_store", "KeyValueStore"),
    "RestApiError": ("photosphere.storage.rest_client", "RestApiError"),
    "StorageConflictError": ("photosphere.storage.gcs_client", "StorageConflictError"),
    "StorageSyncError": ("photosphere.storage.gcs_client", "StorageSyncError"),
}


def __getattr__(name: str) -> Any:
    target = _LAZY_IMPORTS.get(name)
    if target is None:
        raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
    module_name, attr_name = target
    module = __import__(module_name, fromlist=[attr_name])
    return getattr(module, attr_name)
