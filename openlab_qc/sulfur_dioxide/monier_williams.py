"""SO2 calculation for official Monier-Williams alkalimetric titration."""

from __future__ import annotations
from .validations import corrected_titrant_volume, require_positive

SO2_EQUIVALENT_MASS_MG_PER_MEQ = 32.03

def calculate_monier_williams_so2(
    sample_volume_ml: float,
    blank_volume_ml: float,
    naoh_normality_eq_l: float,
    sample_mass_g: float = 50.0,
    standardization_factor: float = 1.0,
) -> float:
    """Return SO2 in mg/kg using standardized NaOH normality.

    Formula: (V_corrected * N * f * 32.03 * 1000) / sample_mass_g.
    Volumes are mL, normality is eq/L, mass is g. The default sample mass
    reflects the user's stated 50 g procedure and can be overridden.
    """
    require_positive("naoh_normality_eq_l", naoh_normality_eq_l)
    require_positive("sample_mass_g", sample_mass_g)
    require_positive("standardization_factor", standardization_factor)
    volume_ml = corrected_titrant_volume(sample_volume_ml, blank_volume_ml)
    return (
        volume_ml * naoh_normality_eq_l * standardization_factor
        * SO2_EQUIVALENT_MASS_MG_PER_MEQ * 1000.0 / sample_mass_g
    )
