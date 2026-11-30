"""Compatibility package for the canonical nested Google Core Ecosystem."""
from pathlib import Path

__path__ = [str(
    Path(__file__).resolve().parent.parent
    / "google"
    / "google_products_services"
    / "google_core_ecosystem"
)]
