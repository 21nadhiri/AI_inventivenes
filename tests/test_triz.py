"""Tests for the deterministic TRIZ data and matrix lookup (no LLM needed)."""
from ainv.triz import MATRIX, PARAMETERS, PRINCIPLES, describe, lookup


def test_vocabulary_sizes():
    assert sorted(PARAMETERS) == list(range(1, 40))
    assert sorted(PRINCIPLES) == list(range(1, 41))


def test_matrix_is_loaded():
    assert len(MATRIX) > 1000
    assert all(1 <= p <= 40 for ids in MATRIX.values() for p in ids)


def test_known_cells():
    # Weight of moving object vs. stress or pressure / strength (Altshuller's table)
    assert lookup(1, 11) == [10, 36, 37, 40]
    assert lookup(1, 14) == [28, 27, 18, 40]


def test_diagonal_is_empty():
    assert lookup(5, 5) == []


def test_describe():
    assert describe([1, 40]) == ['1. Segmentation', '40. Composite materials']
