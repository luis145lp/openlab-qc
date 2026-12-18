"""SO2 calculation for official Monier-Williams procedure ACC-003.

ACC-003 calculates SO2 from the NaOH titre without an explicit blank
subtraction in its controlled equation. Do not apply the Büchi blank
correction to this procedure unless the controlled method is revised.
"""
from __future__ import annotations
from .validations import require_positive, require_non_negative

SO2_EQUIVALENT_MASS_MG_PER_MEQ = 32.03

def calculate_monier_williams_so2(
    naoh_volume_ml: float,
    naoh_normality_eq_l: float,
    sample_mass_g: float = 50.0,
) -> float:
    """Return SO2 in mg/kg using the ACC-003 equation.

    SO2 (mg/kg) = 32.03 * V_NaOH * N * 1000 / Ps.
    V is mL, N is eq/L, and Ps is the actual sample mass in g.
    """
    require_non_negative("naoh_volume_ml", naoh_volume_ml)
    require_positive("naoh_normality_eq_l", naoh_normality_eq_l)
    require_positive("sample_mass_g", sample_mass_g)
    return 32.03 * naoh_volume_ml * naoh_normality_eq_l * 1000.0 / sample_mass_g
