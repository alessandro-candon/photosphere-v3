"""Perceptual hash comparison and index."""

from __future__ import annotations

from collections.abc import Iterable

from photosphere.models.database import MediaRecord

DEFAULT_SIMILARITY_THRESHOLD_PCT = 90.0


def _decode_hash_bits(raw_hash: str) -> tuple[int, int] | None:
    if raw_hash.startswith("0b"):
        bit_str = raw_hash[2:]
        if not bit_str:
            return None
        return int(bit_str, 2), len(bit_str)
    if not raw_hash:
        return None
    return int(raw_hash, 16), len(raw_hash) * 4


def _similarity_from_decoded(
    int_1: int,
    int_2: int,
    total_bits: int,
) -> tuple[int, float, float]:
    """Compute (bit_distance, distance_pct, similarity_pct) from decoded bit ints."""
    raw_distance = (int_1 ^ int_2).bit_count()
    distance_pct = (raw_distance / total_bits) * 100.0 if total_bits else 0.0
    similarity_pct = 100.0 - distance_pct
    return raw_distance, distance_pct, similarity_pct


class PerceptualHashIndex:
    """In-memory index of pre-decoded annotated perceptual hashes."""

    def __init__(self) -> None:
        self._entries: list[tuple[int, int, int, bool, MediaRecord]] = []

    @classmethod
    def from_records(cls, records: Iterable[MediaRecord]) -> PerceptualHashIndex:
        """Build an index from an iterable of existing MediaRecord items."""
        index = cls()
        for record in records:
            index.add(record)
        return index

    def add(self, record: MediaRecord) -> None:
        """Decode and store an annotated record's average_hash if valid."""
        cand = record.average_hash
        has_annotations = bool(record.label_indexes or record.caption_index is not None)
        if not cand or not has_annotations:
            return
        try:
            decoded = _decode_hash_bits(cand)
        except ValueError:
            return
        if decoded is None:
            return
        cand_int, total_bits = decoded
        self._entries.append(
            (cand_int, total_bits, len(cand), cand.startswith("0b"), record)
        )

    def find_similar(
        self,
        average_hash: str | None,
        threshold_pct: float = DEFAULT_SIMILARITY_THRESHOLD_PCT,
    ) -> MediaRecord | None:
        """Return the closest annotated record meeting similarity threshold, if any."""
        if not average_hash:
            return None
        try:
            target_decoded = _decode_hash_bits(average_hash)
        except ValueError:
            return None
        if target_decoded is None:
            return None

        target_int, total_bits = target_decoded
        target_len = len(average_hash)
        is_binary = average_hash.startswith("0b")

        best_match: MediaRecord | None = None
        best_similarity = threshold_pct
        for cand_int, _, cand_len, cand_is_binary, record in self._entries:
            if cand_len != target_len or cand_is_binary != is_binary:
                continue
            _, _, similarity = _similarity_from_decoded(
                target_int, cand_int, total_bits
            )
            if similarity >= best_similarity:
                best_similarity = similarity
                best_match = record
        return best_match
