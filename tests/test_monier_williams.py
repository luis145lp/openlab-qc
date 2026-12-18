import math
import pytest
from openlab_qc.sulfur_dioxide.monier_williams import calculate_monier_williams_so2

def test_monier_williams_acc003_reference_example_50_g():
    assert calculate_monier_williams_so2(0.75, 0.01) == pytest.approx(4.8045)

def test_monier_williams_uses_actual_sample_mass():
    assert calculate_monier_williams_so2(0.75, 0.01, 49.5) == pytest.approx(32.03 * 0.75 * 0.01 * 1000 / 49.5)

@pytest.mark.parametrize("args", [
    (-0.1, 0.01), (0.5, 0.0), (0.5, -0.01), (0.5, 0.01, 0.0),
])
def test_monier_williams_rejects_invalid_inputs(args):
    with pytest.raises(ValueError):
        calculate_monier_williams_so2(*args)

def test_monier_williams_rejects_nan():
    with pytest.raises(ValueError):
        calculate_monier_williams_so2(math.nan, 0.01)
