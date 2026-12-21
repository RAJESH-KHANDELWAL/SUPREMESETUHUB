"""Validated, secret-safe configuration for the Linux Hotspot backend."""
from __future__ import annotations
import json
import os
from pathlib import Path
from typing import Any

DEFAULTS: dict[str, Any] = {
    "uplink_mode": "auto",
    "uplink_priority": ["ethernet", "wifi"],
    "ap_interface": "",
    "ap_ssid": "SupremeSetuHub",
    "ap_channel": 6,
    "client_subnet": "10.42.0.0/24",
    "api_host": "127.0.0.1",
    "api_port": 8765,
}

class ConfigurationError(ValueError):
    """Raised when hotspot configuration is unsafe or invalid."""

def load_config(path: str | Path | None = None) -> dict[str, Any]:
    config = dict(DEFAULTS)
    if path is not None:
        source = Path(path)
        if source.exists():
            try:
                loaded = json.loads(source.read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError) as exc:
                raise ConfigurationError(f"Cannot read configuration: {exc}") from exc
            if not isinstance(loaded, dict):
                raise ConfigurationError("Configuration root must be a JSON object.")
            config.update(loaded)
    config["api_host"] = os.environ.get("HOTSPOT_API_HOST", str(config["api_host"]))
    if "HOTSPOT_API_PORT" in os.environ:
        try:
            config["api_port"] = int(os.environ["HOTSPOT_API_PORT"])
        except ValueError as exc:
            raise ConfigurationError("HOTSPOT_API_PORT must be an integer.") from exc
    validate_config(config)
    return config

def validate_config(config: dict[str, Any]) -> None:
    if config.get("uplink_mode") not in {"auto", "ethernet", "wifi"}:
        raise ConfigurationError("uplink_mode must be auto, ethernet, or wifi.")
    priority = config.get("uplink_priority")
    if not isinstance(priority, list) or not priority or any(x not in {"ethernet", "wifi"} for x in priority):
        raise ConfigurationError("uplink_priority must be a non-empty list of ethernet/wifi.")
    channel = config.get("ap_channel")
    if not isinstance(channel, int) or isinstance(channel, bool) or not 1 <= channel <= 165:
        raise ConfigurationError("ap_channel must be an integer from 1 to 165.")
    port = config.get("api_port")
    if not isinstance(port, int) or isinstance(port, bool) or not 1 <= port <= 65535:
        raise ConfigurationError("api_port must be an integer from 1 to 65535.")
    ssid = config.get("ap_ssid")
    if not isinstance(ssid, str) or not 1 <= len(ssid.encode("utf-8")) <= 32:
        raise ConfigurationError("ap_ssid must be 1-32 UTF-8 bytes.")
    host = config.get("api_host")
    if host not in {"127.0.0.1", "::1", "localhost"}:
        raise ConfigurationError("API must bind to loopback until authentication is configured.")
