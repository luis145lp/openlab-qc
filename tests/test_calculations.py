import pytest

from openlab_qc.calculations import (
    dilution_volume,
    percent_recovery,
    relative_percent_difference,
)


def test_percent_recovery():
    assert percent_recovery(15.0, 5.0, 10.0) == pytest.approx(100.0)


def test_percent_recovery_rejects_zero_added_amount():
    with pytest.raises(ValueError):
        percent_recovery(15.0, 5.0, 0.0)


def test_relative_percent_difference():
    assert relative_percent_difference(10.0, 12.0) == pytest.approx(18.18181818)


def test_relative_percent_difference_rejects_zero_mean():
    with pytest.raises(ValueError):
        relative_percent_difference(0.0, 0.0)


def test_relative_percent_difference_rejects_negative_results():
    with pytest.raises(ValueError):
        relative_percent_difference(-1.0, 2.0)


def test_dilution_volume():
    # Prepare 100 mL at 10 mg/L from a 100 mg/L stock.
    assert dilution_volume(100.0, 10.0, 100.0) == pytest.approx(10.0)


def test_dilution_volume_rejects_target_above_stock():
    with pytest.raises(ValueError):
        dilution_volume(10.0, 20.0, 100.0)
