"""Structural smoke test for WORDPRESS ecosystem."""
from __future__ import annotations

from pathlib import Path

from backend.wordpress.global_ecosystem import (
    GlobalWordPressEcosystemManager,
    get_manager,
)


def test_global_wordpress_manager_identity_and_layer():
    manager = GlobalWordPressEcosystemManager()

    status = manager.status()

    assert status["ecosystem_id"] == "GLOBAL-WORDPRESS-ECOSYSTEM"
    assert status["name"] == "GLOBAL WORDPRESS ECOSYSTEM"
    assert status["layer"] == "BACKEND"
    assert status["implementation_path"] == "backend/wordpress"
    assert status["live_connection_verified"] is False
    assert status["remote_operations_enabled"] is False


def test_global_wordpress_manager_health_checks_backend_files():
    result = GlobalWordPressEcosystemManager().health()

    assert result["success"] is True
    assert result["status"] == "STRUCTURE_READY"
    assert result["checks"] == {
        "controller.py": True,
        "service.py": True,
        "registry.py": True,
        "connection.py": True,
    }


def test_get_manager_returns_shared_instance():
    assert get_manager() is get_manager()


def test_ci_python_and_php_entrypoints_exist():
    root = ROOT
    assert (root / "backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_backend_global_wordpress_ecosystem/ci_backend_global_wordpress_ecosystem.py").is_file()
    assert (root / "backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_backend_global_wordpress_ecosystem/ci_backend_global_wordpress_ecosystem.php").is_file()

import importlib.util
from pathlib import Path
import re

ROOT = next(p for p in Path(__file__).resolve().parents if (p / "backend/wordpress").is_dir())
SOURCE = ROOT / "backend/wordpress/global_ecosystem/global_wordpress_ecosystem/deployment/global_ecosystem/global_deployment_ecosystem" / "wordpress_deployment.py"
spec = importlib.util.spec_from_file_location("wordpress_deployment", SOURCE)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

def test_manifest():
    manifest = module.build_manifest(ROOT)
    assert manifest["remote_deployment"] is False
    assert manifest["mirror_root"] == "SUPREMESETUHUB"
    files = manifest["files"]
    assert any(p.endswith("/supreme_setu_hub/supreme_setu_hub.php") for p in files)
    assert any(p.endswith("/dr_rajesh_khandelwal_ibc/dr-rajesh-khandelwal-ibc.php") for p in files)
    assert all(re.fullmatch(r"[0-9a-f]{64}", digest) for digest in files.values())

def test_manifest_repeatable():
    assert module.build_manifest(ROOT) == module.build_manifest(ROOT)

import hashlib
import json
import pytest


stage = module.stage

def test_stage(tmp_path):
    dest = tmp_path / "stage"
    stage(ROOT, dest)
    manifest = json.loads((dest / "manifest.json").read_text())
    for relative, digest in manifest["files"].items():
        assert hashlib.sha256((dest / "SUPREMESETUHUB" / relative).read_bytes()).hexdigest() == digest
    for gate in ("supremesetuhub/supremesetuhub.php", "dr-rajesh-khandelwal-ibc/dr-rajesh-khandelwal-ibc.php"):
        content = (dest / "wordpress-gates" / gate).read_text()
        assert " * Version: " in content
        assert "_GATE_FILE', __FILE__)" in content
    with pytest.raises(FileExistsError):
        stage(ROOT, dest)
