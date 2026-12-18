"""SO2 calculation for modified Monier-Williams Büchi procedure ACC-007.

ACC-007 uses 3% hydrogen peroxide as receiver, 0.01 N NaOH and a
potentiometric endpoint of pH 4.75–4.8. The analytical blank is subtracted.
"""
from __future__ import annotations
from .validations import corrected_titrant_volume, require_positive

SO2_EQUIVALENT_MASS_MG_PER_MEQ = 32.03
ENDPOINT_PH_MIN = 4.75
ENDPOINT_PH_MAX = 4.80

def calculate_buchi_ph_so2(
    sample_volume_ml: float,
    blank_volume_ml: float,
    naoh_normality_eq_l: float,
    endpoint_ph: float,
    sample_mass_g: float = 20.0,
) -> float:
    """Return SO2 in mg/kg using the ACC-007 equation.

    SO2 (mg/kg) = 32.03 * (VNaOH - VB) * N * 1000 / Ps.
    The pH reading is recorded and checked against the SOP endpoint range;
    it is not an extra factor in the stoichiometric equation.
    """
    require_positive("naoh_normality_eq_l", naoh_normality_eq_l)
    require_positive("sample_mass_g", sample_mass_g)
    if not ENDPOINT_PH_MIN <= endpoint_ph <= ENDPOINT_PH_MAX:
        raise ValueError(f"endpoint_ph must be between {ENDPOINT_PH_MIN} and {ENDPOINT_PH_MAX}")
    corrected_volume = corrected_titrant_volume(sample_volume_ml, blank_volume_ml)
    return 32.03 * corrected_volume * naoh_normality_eq_l * 1000.0 / sample_mass_g
