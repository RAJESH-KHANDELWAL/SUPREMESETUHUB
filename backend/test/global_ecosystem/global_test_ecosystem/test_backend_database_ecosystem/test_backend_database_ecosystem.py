"""Manifest contract test for py_backend_database_ecosystem."""
from backend.py.global_ecosystem.global_py_ecosystem.py_backend_database_ecosystem.py_backend_database_ecosystem import PyBackendDatabaseEcosystem
from pathlib import Path

def test_database_manifest():
    m = PyBackendDatabaseEcosystem.manifest()
    assert m["name"] == "py_backend_database_ecosystem"
    assert m["layer"] == "database"
    assert m["scope"] == "backend"
    assert m["language"] == "python"
    assert m["global"] is False
    assert m["ready"] is True
    assert Path(m["entry_file"]).is_file()
    assert Path(m["directory"]).is_dir()
