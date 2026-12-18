import pytest
from openlab_qc.sulfur_dioxide.buchi import calculate_buchi_ph_so2

def test_buchi_ph_reference_example_20_g():
    expected = (0.30 * 0.01 * 64.0648 * 1000.0) / (2.0 * 20.0)
    assert calculate_buchi_ph_so2(0.30, 0.0, 0.01, 4.5) == pytest.approx(expected)

def test_buchi_ph_corrects_blank():
    assert calculate_buchi_ph_so2(0.35, 0.05, 0.01, 4.5) == pytest.approx(
        calculate_buchi_ph_so2(0.30, 0.0, 0.01, 4.5)
    )

def test_buchi_ph_endpoint_is_metadata_and_validated():
    assert calculate_buchi_ph_so2(0.30, 0.0, 0.01, 4.5) > 0
    with pytest.raises(ValueError):
        calculate_buchi_ph_so2(0.30, 0.0, 0.01, 15.0)

@pytest.mark.parametrize("args", [
    (0.3, 0.4, 0.01, 4.5), (-0.1, 0.0, 0.01, 4.5),
    (0.3, -0.1, 0.01, 4.5), (0.3, 0.0, 0.0, 4.5),
    (0.3, 0.0, 0.01, 4.5, 0.0),
])
def test_buchi_ph_rejects_invalid_inputs(args):
    with pytest.raises(ValueError):
        calculate_buchi_ph_so2(*args)
