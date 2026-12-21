"""Pytest-compatible bridge to the canonical Adobe Provider contract tests."""
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

REPOSITORY_ROOT = Path(__file__).resolve().parents[7]
CANONICAL_TEST = (
    REPOSITORY_ROOT
    / "backend/test/global_ecosystem/global_test_ecosystem/py/global_ecosystem/global_py_ecosystem"
    / "py_adobe_ecosystem/py_adobe_provider_ecosystem/test_adobe_provider_ecosystem.py"
)
if not CANONICAL_TEST.is_file():
    raise FileNotFoundError(f"Canonical Adobe Provider Python test is missing: {CANONICAL_TEST}")

SPEC = spec_from_file_location("adobe_provider_contract_tests", CANONICAL_TEST)
if SPEC is None or SPEC.loader is None:
    raise ImportError(f"Cannot load canonical Adobe Provider tests: {CANONICAL_TEST}")
MODULE = module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)

class TestAdobeProviderEcosystem(MODULE.AdobeProviderEcosystemTests):
    """Expose canonical unittest contracts to the compatibility pytest suite."""
