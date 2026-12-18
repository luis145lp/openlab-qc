"""SO2 calculation for modified Monier-Williams pH-electrode titration.

This is the alkalimetric variant: steam-distilled SO2 is absorbed in hydrogen
peroxide and the resulting acidity is titrated with standardized NaOH. It is
not BUCHI's separate iodometric back-titration using iodine and thiosulfate.
"""

from __future__ import annotations
from .validations import corrected_titrant_volume, require_finite, require_positive

SO2_MOLAR_MASS_G_MOL = 64.0648
SO2_VALENCY = 2

def calculate_buchi_ph_so2(
    sample_volume_ml: float,
    blank_volume_ml: float,
    naoh_molarity_mol_l: float,
    endpoint_ph: float,
    sample_mass_g: float = 20.0,
    titrant_factor: float = 1.0,
) -> float:
    """Return SO2 in mg/kg for the pH-electrode alkalimetric variant.

    Formula: (V_corrected * c * M(SO2) * f * 1000) / (z * sample_mass_g).
    Volumes are mL, NaOH molarity is mol/L, mass is g. Endpoint pH is
    recorded as method metadata; it is not part of the stoichiometric
    equation. The endpoint must be taken from the controlled lab procedure.
    """
    require_positive("naoh_molarity_mol_l", naoh_molarity_mol_l)
    require_positive("sample_mass_g", sample_mass_g)
    require_positive("titrant_factor", titrant_factor)
    require_finite("endpoint_ph", endpoint_ph)
    if not 0.0 <= endpoint_ph <= 14.0:
        raise ValueError("endpoint_ph must be between 0 and 14")
    volume_ml = corrected_titrant_volume(sample_volume_ml, blank_volume_ml)
    return (
        volume_ml * naoh_molarity_mol_l * SO2_MOLAR_MASS_G_MOL
        * titrant_factor * 1000.0 / (SO2_VALENCY * sample_mass_g)
    )
