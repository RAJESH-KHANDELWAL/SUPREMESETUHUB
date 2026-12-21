"""Adobe Provider Ecosystem Python regression-test entry point.

Reuses the provider registry contract suite maintained by the Adobe Provider API
ecosystem, so provider and provider-API checks cannot drift apart.
"""
from __future__ import annotations

import importlib.util
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[7]
SOURCE = (
    ROOT
    / "backend/test/global_ecosystem/global_test_ecosystem/test_adobe_ecosystem"
    / "py/py_adobe_provider_api_ecosystem/test_adobe_provider_api_ecosystem.py"
)
if not SOURCE.is_file():
    raise FileNotFoundError(f"Canonical Adobe Provider API tests are missing: {SOURCE}")

spec = importlib.util.spec_from_file_location("adobe_provider_api_contract_tests", SOURCE)
if spec is None or spec.loader is None:
    raise RuntimeError(f"Unable to load canonical Adobe Provider API tests: {SOURCE}")
module = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = module
spec.loader.exec_module(module)

suite = unittest.defaultTestLoader.loadTestsFromModule(module)
result = unittest.TextTestRunner(verbosity=2).run(suite)
raise SystemExit(0 if result.wasSuccessful() else 1)
