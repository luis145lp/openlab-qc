import math
import pytest

from openlab_qc.sulfur_dioxide.quality_control import (
    DUPLICATE_CVR_LIMIT_PERCENT,
    calculate_duplicate_cvr,
    evaluate_duplicate_pair,
    evaluate_fortification_recovery,
)


def test_duplicate_cvr_identical_results_is_zero():
    assert calculate_duplicate_cvr(100.0, 100.0) == pytest.approx(0.0)


def test_duplicate_cvr_pair_uses_sample_standard_deviation():
    expected = (math.sqrt(200.0) / 110.0) * 100.0
    assert calculate_duplicate_cvr(100.0, 120.0) == pytest.approx(expected)


def test_duplicate_pair_passes_at_or_below_method_limit():
    result = evaluate_duplicate_pair(100.0, 110.0)
    assert result.limit_percent == DUPLICATE_CVR_LIMIT_PERCENT
    assert result.accepted is True


def test_duplicate_pair_fails_above_method_limit():
    result = evaluate_duplicate_pair(100.0, 140.0)
    assert result.accepted is False


@pytest.mark.parametrize("values", [
    (-1.0, 2.0), (2.0, -1.0), (0.0, 0.0),
    (float("nan"), 2.0), (2.0, float("inf")),
])
def test_duplicate_cvr_rejects_invalid_or_undefined_values(values):
    with pytest.raises(ValueError):
        calculate_duplicate_cvr(*values)


def test_fortification_recovery_100_percent():
    result = evaluate_fortification_recovery(30.0, 20.0, 10.0)
    assert result["recovery_percent"] == pytest.approx(100.0)
    assert result["accepted"] is True


@pytest.mark.parametrize("fortified,base,added,accepted", [
    (28.0, 20.0, 10.0, True),
    (32.0, 20.0, 10.0, True),
    (27.9, 20.0, 10.0, False),
    (32.1, 20.0, 10.0, False),
])
def test_fortification_recovery_acceptance_range(fortified, base, added, accepted):
    assert evaluate_fortification_recovery(fortified, base, added)["accepted"] is accepted
