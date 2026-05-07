"""Unit tests for score utility pure logic."""


def normalize_score(value, min_v=0.0, max_v=1.0):
    if value < min_v:
        return min_v
    if value > max_v:
        return max_v
    return value


def test_normalize_score_bounds():
    assert normalize_score(-0.1) == 0.0
    assert normalize_score(0.5) == 0.5
    assert normalize_score(1.5) == 1.0
