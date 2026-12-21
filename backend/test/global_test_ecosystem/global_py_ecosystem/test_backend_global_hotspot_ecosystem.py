"""Backend Global Hotspot structure, config and API contract tests."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
BASE = ROOT / "hotspot/global_ecosystem/global_hotspot_ecosystem/backend_global_hotspot_ecosystem"
sys.path.insert(0, str(BASE))

from config import ConfigurationError, load_config, validate_config
from api import build_status

def test_backend_hotspot_files_exist():
    for name in ("README.md", "manager.py", "config.py", "api.py", "service.py", "config.example.json"):
        assert (BASE / name).is_file(), f"Missing {name}"

def test_example_config_is_valid():
    config = load_config(BASE / "config.example.json")
    assert config["uplink_mode"] == "auto"
    assert config["uplink_priority"] == ["ethernet", "wifi"]
    assert config["api_host"] == "127.0.0.1"

def test_api_status_is_read_only():
    config = load_config(BASE / "config.example.json")
    payload = build_status(config, probe=lambda: {"supported": True})
    assert payload["ecosystem"] == "BACKEND GLOBAL HOTSPOT ECOSYSTEM"
    assert payload["configuration_applied"] is False
    assert payload["preflight"]["supported"] is True

def test_invalid_public_bind_is_rejected():
    config = dict(load_config(BASE / "config.example.json"))
    config["api_host"] = "0.0.0.0"
    try:
        validate_config(config)
    except ConfigurationError:
        return
    raise AssertionError("Public API binding must be rejected by default")

if __name__ == "__main__":
    test_backend_hotspot_files_exist()
    test_example_config_is_valid()
    test_api_status_is_read_only()
    test_invalid_public_bind_is_rejected()
    print("Backend Global Hotspot tests: PASS")
