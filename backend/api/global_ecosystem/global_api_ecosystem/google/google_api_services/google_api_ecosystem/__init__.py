"""Compatibility import path plus the per-offering Google API package tree."""
from pathlib import Path

_alias_root = Path(__file__).resolve().parent
_canonical_root = _alias_root.parents[3] / "google_api_ecosystem"
__path__ = [str(_alias_root), str(_canonical_root)]
