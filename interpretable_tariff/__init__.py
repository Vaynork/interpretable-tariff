"""Interpretable one-way relativity tariff model for insurance pricing."""
from .datasets import synthetic_portfolio
from .tariff import TariffModel

__all__ = ["TariffModel", "synthetic_portfolio"]
__version__ = "0.1.0"
