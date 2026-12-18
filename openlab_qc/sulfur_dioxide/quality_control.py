"""Quality-control calculations for ACC-003 and ACC-007.

The controlled procedures specify CVr <= 14.1% for duplicate results but
do not reproduce the CVr equation in the procedure text reviewed. This
module uses the conventional sample coefficient of variation for a pair
(n=2). The technical owner must confirm this operational definition against
the validation/verification record before regulated routine use.
"""
from __future__ import annotations

import math
from dataclasses import dataclass

from .validations import require_finite, require_non_negative

DUPLICATE_CVR_LIMIT_PERCENT = 14.1
FORTIFICATION_RECOVERY_MIN_PERCENT = 80.0
FORTIFICATION_RECOVERY_MAX_PERCENT = 120.0


@dataclass(frozen=True)
class DuplicateQCResult:
    result_1_mg_kg: float
    result_2_mg_kg: float
    mean_mg_kg: float
    standard_deviation_mg_kg: float
    cvr_percent: float
    limit_percent: float
    accepted: bool


def calculate_duplicate_cvr(result_1_mg_kg: float, result_2_mg_kg: float) -> float:
    """Calculate sample CV (%) for two non-negative duplicate results.

    s = sqrt(((x1 - mean)^2 + (x2 - mean)^2) / (n - 1)), n=2
    CVr (%) = (s / mean) * 100

    A zero mean has no defined CV and is rejected for explicit review.
    """
    require_non_negative("result_1_mg_kg", result_1_mg_kg)
    require_non_negative("result_2_mg_kg", result_2_mg_kg)
    mean = (result_1_mg_kg + result_2_mg_kg) / 2.0
    if mean == 0:
        raise ValueError("CVr is undefined when the duplicate mean is zero")
    standard_deviation = math.sqrt(
        ((result_1_mg_kg - mean) ** 2 + (result_2_mg_kg - mean) ** 2)
    )
    return (standard_deviation / mean) * 100.0


def evaluate_duplicate_pair(
    result_1_mg_kg: float,
    result_2_mg_kg: float,
    limit_percent: float = DUPLICATE_CVR_LIMIT_PERCENT,
) -> DuplicateQCResult:
    """Calculate duplicate CVr and compare it with the method's 14.1% limit."""
    require_finite("limit_percent", limit_percent)
    if limit_percent <= 0:
        raise ValueError("limit_percent must be greater than zero")
    cvr = calculate_duplicate_cvr(result_1_mg_kg, result_2_mg_kg)
    mean = (result_1_mg_kg + result_2_mg_kg) / 2.0
    sd = math.sqrt(
        ((result_1_mg_kg - mean) ** 2 + (result_2_mg_kg - mean) ** 2)
    )
    return DuplicateQCResult(
        result_1_mg_kg=result_1_mg_kg,
        result_2_mg_kg=result_2_mg_kg,
        mean_mg_kg=mean,
        standard_deviation_mg_kg=sd,
        cvr_percent=cvr,
        limit_percent=limit_percent,
        accepted=cvr <= limit_percent,
    )


def evaluate_fortification_recovery(
    fortified_result_mg_kg: float,
    unfortified_result_mg_kg: float,
    added_so2_mg_kg: float,
) -> dict[str, float | bool]:
    """Calculate recovery (%) and compare with the ACC-003/ACC-007 80–120% range."""
    require_non_negative("fortified_result_mg_kg", fortified_result_mg_kg)
    require_non_negative("unfortified_result_mg_kg", unfortified_result_mg_kg)
    require_finite("added_so2_mg_kg", added_so2_mg_kg)
    if added_so2_mg_kg <= 0:
        raise ValueError("added_so2_mg_kg must be greater than zero")
    recovery = (
        (fortified_result_mg_kg - unfortified_result_mg_kg)
        / added_so2_mg_kg
    ) * 100.0
    return {
        "recovery_percent": recovery,
        "accepted": FORTIFICATION_RECOVERY_MIN_PERCENT <= recovery <= FORTIFICATION_RECOVERY_MAX_PERCENT,
        "minimum_percent": FORTIFICATION_RECOVERY_MIN_PERCENT,
        "maximum_percent": FORTIFICATION_RECOVERY_MAX_PERCENT,
    }
