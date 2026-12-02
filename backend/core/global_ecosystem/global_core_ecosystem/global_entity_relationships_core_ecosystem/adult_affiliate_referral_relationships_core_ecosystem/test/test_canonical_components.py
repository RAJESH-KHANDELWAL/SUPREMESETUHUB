from pathlib import Path
import ast
import importlib.util

BASE = Path(__file__).resolve().parents[1]


def _load_manager(component):
    path = BASE / component / "manager.py"
    spec = importlib.util.spec_from_file_location(f"pilot_{component}_manager", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_canonical_component_managers_have_python_php_parity_files():
    for component in ("models", "schemas", "services", "events"):
        assert (BASE / component / "__init__.py").is_file()
        assert (BASE / component / "manager.py").is_file()
        assert (BASE / component / "manager.php").is_file()
        ast.parse((BASE / component / "manager.py").read_text(encoding="utf-8"))


def test_canonical_manager_status_is_explicit():
    for component in ("models", "schemas", "services", "events"):
        manager = _load_manager(component)
        status = manager.get_manager().status()
        assert status["success"] is True
        assert status["component"] == component
        assert status["ecosystem_type"] == "CORE"


def test_compatibility_loader_loads_legacy_package():
    for component in ("models", "schemas", "services", "events"):
        manager = _load_manager(component)
        legacy = manager.get_manager().load_compatibility_module()
        assert Path(legacy.__file__).resolve() == (
            BASE / component / "manager.py"
        ).resolve().parent.parent.joinpath(
            manager.LEGACY_MODULE, "__init__.py"
        ).resolve()
        assert legacy.__package__.startswith("_global_entity_relationships_")
