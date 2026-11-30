"""Compatibility import path plus the per-offering Google Core package tree."""
from pathlib import Path

_alias_root = Path(__file__).resolve().parent
_canonical_root = _alias_root.parents[2] / "google_core_ecosystem"
__path__ = [str(_alias_root), str(_canonical_root)]
