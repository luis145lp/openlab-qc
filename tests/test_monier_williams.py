import math
import pytest
from openlab_qc.sulfur_dioxide.monier_williams import calculate_monier_williams_so2

def test_monier_williams_reference_example_50_g():
    assert calculate_monier_williams_so2(0.75, 0.0, 0.01) == pytest.approx(4.8045)

def test_monier_williams_corrects_blank():
    assert calculate_monier_williams_so2(0.80, 0.05, 0.01) == pytest.approx(4.8045)

def test_monier_williams_applies_standardization_factor():
    assert calculate_monier_williams_so2(0.75, 0.0, 0.01, standardization_factor=1.02) == pytest.approx(4.90059)

@pytest.mark.parametrize("args", [
    (0.5, 0.6, 0.01), (-0.1, 0.0, 0.01), (0.5, -0.1, 0.01),
    (0.5, 0.0, 0.0), (0.5, 0.0, 0.01, 0.0),
])
def test_monier_williams_rejects_invalid_inputs(args):
    with pytest.raises(ValueError):
        calculate_monier_williams_so2(*args)

def test_monier_williams_rejects_nan():
    with pytest.raises(ValueError):
        calculate_monier_williams_so2(math.nan, 0.0, 0.01)
