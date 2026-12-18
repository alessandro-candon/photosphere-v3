"""Unit tests for photosphere.dedup.hashing."""

from __future__ import annotations

import pytest

from photosphere.dedup.hashing import PerceptualHashIndex
from photosphere.models.database import FileType, MediaRecord


def test_perceptual_hash_index_handles_malformed_and_unannotated() -> None:
    existing = MediaRecord(
        hash="a" * 40,
        average_hash="ffff" * 16,
        source_bucket_uri="gs://b/a.jpg",
        file_type=FileType.IMAGE,
        label_indexes=[0, 1],
        caption_index=0,
    )
    unannotated = MediaRecord(
        hash="b" * 40,
        average_hash="ffff" * 16,
        source_bucket_uri="gs://b/b.jpg",
        file_type=FileType.IMAGE,
        label_indexes=[],
        caption_index=None,
    )
    malformed = MediaRecord(
        hash="c" * 40,
        average_hash="zzzz" * 16,
        source_bucket_uri="gs://b/c.jpg",
        file_type=FileType.IMAGE,
        label_indexes=[0],
        caption_index=0,
    )

    empty_index = PerceptualHashIndex.from_records([unannotated, malformed])
    assert empty_index.find_similar("ffff" * 16) is None

    index = PerceptualHashIndex.from_records([malformed, existing])
    assert index.find_similar(None) is None
    assert index.find_similar("zzzz" * 16) is None
    assert index.find_similar("0b") is None
    assert index.find_similar("ffff" * 16, threshold_pct=90.0) is existing
    assert index.find_similar("0000" * 16, threshold_pct=90.0) is None


@pytest.mark.parametrize(
    ("hash1", "hash2", "should_match"),
    [
        ("ffff" * 16, "ffff" * 16, True),
        ("ffff" * 16, "0000" * 16, False),
        ("0b" + "1" * 64, "0b" + "1" * 60 + "0000", True),
        ("0b" + "1" * 64, "ffff" * 16, False),
        ("ffff" * 16, "ffff" * 8, False),
        ("zzzz" * 16, "ffff" * 16, False),
        ("", "ffff" * 16, False),
    ],
)
def test_perceptual_hash_index_similarity_thresholds(
    hash1: str, hash2: str, should_match: bool
) -> None:
    candidate = MediaRecord(
        hash="d" * 40,
        average_hash=hash2,
        source_bucket_uri="gs://b/d.jpg",
        file_type=FileType.IMAGE,
        label_indexes=[0],
        caption_index=0,
    )
    index = PerceptualHashIndex.from_records([candidate])
    indexed = index.find_similar(hash1, threshold_pct=90.0)
    if should_match:
        assert indexed is candidate
    else:
        assert indexed is None


def test_perceptual_hash_index_incremental_add() -> None:
    index = PerceptualHashIndex()
    assert index.find_similar("ffff" * 16) is None

    unannotated = MediaRecord(
        hash="a" * 40,
        average_hash="ffff" * 16,
        source_bucket_uri="gs://b/a.jpg",
        file_type=FileType.IMAGE,
    )
    index.add(unannotated)
    assert index.find_similar("ffff" * 16) is None

    annotated = MediaRecord(
        hash="b" * 40,
        average_hash="ffff" * 16,
        source_bucket_uri="gs://b/b.jpg",
        file_type=FileType.IMAGE,
        label_indexes=[1],
        caption_index=0,
    )
    index.add(annotated)
    assert index.find_similar("ffff" * 16) is annotated
