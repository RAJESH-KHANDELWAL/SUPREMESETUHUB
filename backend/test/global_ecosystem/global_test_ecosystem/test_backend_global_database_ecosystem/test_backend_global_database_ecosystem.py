"""Manifest contract test for py_backend_global_database_ecosystem."""
from backend.py.global_ecosystem.global_py_ecosystem.py_backend_global_database_ecosystem.py_backend_global_database_ecosystem import PyBackendGlobalDatabaseEcosystem
from pathlib import Path

def test_global_database_manifest():
    m = PyBackendGlobalDatabaseEcosystem.manifest()
    assert m["name"] == "py_backend_global_database_ecosystem"
    assert m["layer"] == "global_database"
    assert m["scope"] == "backend"
    assert m["language"] == "python"
    assert m["global"] is True
    assert m["ready"] is True
    assert Path(m["entry_file"]).is_file()
    assert Path(m["directory"]).is_dir()
