"""Manifest contract test for py_backend_database_engine_ecosystem."""
from backend.py.global_ecosystem.global_py_ecosystem.py_backend_database_engine_ecosystem.py_backend_database_engine_ecosystem import PyBackendDatabaseEngineEcosystem
from pathlib import Path

def test_database_engine_manifest():
    m = PyBackendDatabaseEngineEcosystem.manifest()
    assert m["name"] == "py_backend_database_engine_ecosystem"
    assert m["layer"] == "database_engine"
    assert m["scope"] == "backend"
    assert m["language"] == "python"
    assert m["global"] is False
    assert m["ready"] is True
    assert Path(m["entry_file"]).is_file()
    assert Path(m["directory"]).is_dir()
