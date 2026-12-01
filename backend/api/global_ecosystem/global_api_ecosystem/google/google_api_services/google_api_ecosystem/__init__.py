"""Compatibility import path for the canonical Google API Ecosystem package."""
from pathlib import Path
__path__ = [str(Path(__file__).resolve().parents[2] / "google_api_ecosystem")]
