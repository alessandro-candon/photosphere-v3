"""Deterministic minified JSON key-value store for labels and captions."""

from __future__ import annotations

import json
from collections.abc import Mapping
from pathlib import Path
from typing import Any

from photosphere.models.database import KeyValueDictionary


class KeyValueStore:
    """Minified integer-key JSON store with O(1) reverse lookup and atomic flush."""

    def __init__(self, db_path: Path) -> None:
        self.db_path = db_path
        self.store: dict[str, str] = {}
        self.next_index = 0
        self._value_to_index: dict[str, int] = {}

    def _rebuild_index(self) -> None:
        self._value_to_index = {}
        for idx_str, stored in self.store.items():
            self._value_to_index.setdefault(stored, int(idx_str))

    @classmethod
    def from_mapping(
        cls,
        db_path: Path,
        raw: Mapping[str, Any] | None,
        *,
        flush: bool = False,
    ) -> KeyValueStore:
        """Construct a KeyValueStore from a validated mapping and optionally flush."""
        instance = cls(db_path)
        if raw:
            validated = KeyValueDictionary.model_validate(dict(raw))
            instance.store = dict(validated.root)
            instance.next_index = max((int(k) for k in instance.store), default=-1) + 1
            instance._rebuild_index()
            if flush:
                instance.flush_to_disk()
        return instance

    def add_unique_value(self, value: str) -> int:
        """Return existing index for value in O(1) or allocate a sequential key."""
        existing = self._value_to_index.get(value)
        if existing is not None:
            return existing
        assigned = self.next_index
        self.store[str(assigned)] = value
        self._value_to_index[value] = assigned
        self.next_index += 1
        return assigned

    def add_unique_multiple_values(self, values: list[str]) -> list[int]:
        """Insert a list of tag values and return their integer dictionary indexes."""
        return [self.add_unique_value(item) for item in values]

    def set_value_at_index(self, index: int | str, value: str) -> None:
        """Set translation entry at an explicit index without altering next_index."""
        key = str(index)
        if key not in self.store:
            self.store[key] = value
            numeric = int(key)
            self._value_to_index.setdefault(value, numeric)
            if numeric >= self.next_index:
                self.next_index = numeric + 1

    def flush_to_disk(self) -> None:
        """Atomically write minified JSON dictionary."""
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        tmp_path = self.db_path.with_suffix(".json.tmp")
        serialized = json.dumps(self.store, separators=(",", ":"), ensure_ascii=False)
        tmp_path.write_text(serialized, encoding="utf-8")
        tmp_path.replace(self.db_path)
