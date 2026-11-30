"""Compatibility package for the canonical nested Google API Ecosystem."""
from pathlib import Path

__path__ = [str(
    Path(__file__).resolve().parent.parent
    / "google"
    / "google_api_services"
    / "google_api_ecosystem"
)]
