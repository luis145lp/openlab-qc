"""Shared input validation for sulfur dioxide calculation procedures."""

from __future__ import annotations
import math

def require_finite(name: str, value: float) -> None:
    if not math.isfinite(value):
        raise ValueError(f"{name} must be a finite number")

def require_positive(name: str, value: float) -> None:
    require_finite(name, value)
    if value <= 0:
        raise ValueError(f"{name} must be greater than zero")

def require_non_negative(name: str, value: float) -> None:
    require_finite(name, value)
    if value < 0:
        raise ValueError(f"{name} must be non-negative")

def corrected_titrant_volume(sample_volume_ml: float, blank_volume_ml: float) -> float:
    require_non_negative("sample_volume_ml", sample_volume_ml)
    require_non_negative("blank_volume_ml", blank_volume_ml)
    corrected = sample_volume_ml - blank_volume_ml
    if corrected < 0:
        raise ValueError("blank_volume_ml cannot exceed sample_volume_ml")
    return corrected
