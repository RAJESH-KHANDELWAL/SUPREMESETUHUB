"""Structural parity tests for Apple shared Core component managers."""
from pathlib import Path

APPLE_CORE_ROOT = Path(__file__).resolve().parents[1]
SHARED_COMPONENTS = (
    "compatibility", "configuration", "contracts", "documentation", "events",
    "exceptions", "orchestration", "security", "testing", "utilities", "validation",
)

def test_shared_core_components_have_python_and_php_managers() -> None:
    for component in SHARED_COMPONENTS:
        folder = APPLE_CORE_ROOT / f"apple_shared_{component}_core_ecosystem"
        assert (folder / "manager.py").is_file(), f"Missing Python manager: {folder}"
        assert (folder / "manager.php").is_file(), f"Missing PHP manager: {folder}"

def test_shared_python_managers_expose_metadata_contract() -> None:
    for component in SHARED_COMPONENTS:
        manager = APPLE_CORE_ROOT / f"apple_shared_{component}_core_ecosystem" / "manager.py"
        source = manager.read_text(encoding="utf-8")
        assert "def get_manager()" in source
        assert "def status(" in source
        assert '"live_connection_verified": False' in source
