import pytest
from openlab_qc.sulfur_dioxide.buchi import calculate_buchi_ph_so2

def test_buchi_acc007_reference_example_20_g():
    expected = 32.03 * 0.30 * 0.01 * 1000 / 20.0
    assert calculate_buchi_ph_so2(0.35, 0.05, 0.01, 4.80) == pytest.approx(expected)

def test_buchi_corrects_analytical_blank():
    assert calculate_buchi_ph_so2(0.35, 0.05, 0.01, 4.75) == pytest.approx(
        calculate_buchi_ph_so2(0.30, 0.0, 0.01, 4.75)
    )

@pytest.mark.parametrize("endpoint", [4.75, 4.78, 4.80])
def test_buchi_accepts_acc007_endpoint_range(endpoint):
    assert calculate_buchi_ph_so2(0.30, 0.0, 0.01, endpoint) >= 0

@pytest.mark.parametrize("endpoint", [4.74, 4.81, 15.0])
def test_buchi_rejects_endpoint_outside_acc007_range(endpoint):
    with pytest.raises(ValueError):
        calculate_buchi_ph_so2(0.30, 0.0, 0.01, endpoint)

@pytest.mark.parametrize("args", [
    (0.3, 0.4, 0.01, 4.8), (-0.1, 0.0, 0.01, 4.8),
    (0.3, -0.1, 0.01, 4.8), (0.3, 0.0, 0.0, 4.8),
    (0.3, 0.0, 0.01, 4.8, 0.0),
])
def test_buchi_rejects_invalid_inputs(args):
    with pytest.raises(ValueError):
        calculate_buchi_ph_so2(*args)
