"""Core calculations for OpenLab QC.

All volume and concentration units must be consistent within each calculation.
These functions are educational utilities and are not a substitute for validated
laboratory procedures or independent review.
"""

from __future__ import annotations


def percent_recovery(
    fortified_result: float,
    unfortified_result: float,
    added_amount: float,
) -> float:
    """Return percentage recovery from a fortified sample.

    Formula:
        recovery (%) = ((fortified - unfortified) / added_amount) * 100

    The three arguments must use the same amount/concentration basis.
    """
    if added_amount <= 0:
        raise ValueError("added_amount must be greater than zero")

    return ((fortified_result - unfortified_result) / added_amount) * 100.0


def relative_percent_difference(result_1: float, result_2: float) -> float:
    """Return relative percent difference (RPD) between two results.

    Formula:
        RPD (%) = abs(result_1 - result_2) / mean(result_1, result_2) * 100

    Results must be non-negative and their mean must be greater than zero.
    """
    if result_1 < 0 or result_2 < 0:
        raise ValueError("results must be non-negative")

    mean_result = (result_1 + result_2) / 2.0
    if mean_result == 0:
        raise ValueError("the mean of the results must be greater than zero")

    return abs(result_1 - result_2) / mean_result * 100.0


def dilution_volume(
    stock_concentration: float,
    target_concentration: float,
    final_volume: float,
) -> float:
    """Return the stock-solution volume required for a dilution.

    Uses C1 * V1 = C2 * V2. Concentrations must share the same units and
    volumes must share the same units. The target concentration cannot exceed
    the stock concentration for a dilution.
    """
    if stock_concentration <= 0:
        raise ValueError("stock_concentration must be greater than zero")
    if target_concentration < 0:
        raise ValueError("target_concentration must be non-negative")
    if target_concentration > stock_concentration:
        raise ValueError("target_concentration cannot exceed stock_concentration")
    if final_volume <= 0:
        raise ValueError("final_volume must be greater than zero")

    return (target_concentration * final_volume) / stock_concentration
