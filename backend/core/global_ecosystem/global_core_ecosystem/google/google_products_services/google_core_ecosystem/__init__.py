"""Compatibility import path for the canonical Google Core Ecosystem package."""
from pathlib import Path
__path__ = [str(Path(__file__).resolve().parents[2] / "google_core_ecosystem")]
