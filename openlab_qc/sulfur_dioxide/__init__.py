"""Sulfur dioxide calculations for documented analytical procedures."""

from .monier_williams import calculate_monier_williams_so2
from .buchi import calculate_buchi_ph_so2

__all__ = [
    "calculate_monier_williams_so2",
    "calculate_buchi_ph_so2",
]
