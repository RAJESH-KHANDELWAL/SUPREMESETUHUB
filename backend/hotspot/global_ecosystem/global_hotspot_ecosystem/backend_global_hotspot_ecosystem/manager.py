#!/usr/bin/env python3
"""Linux Hotspot preflight/status manager. Read-only; never changes host networking."""
from __future__ import annotations
import json
import shutil
import subprocess
import sys
from typing import Any

COMMANDS = ("nmcli", "iw", "ip", "nft", "hostapd", "dnsmasq")

def _run(args: list[str]) -> dict[str, Any]:
    try:
        result = subprocess.run(args, capture_output=True, text=True, timeout=8, check=False)
        return {"available": True, "returncode": result.returncode,
                "stdout": result.stdout.strip(), "stderr": result.stderr.strip()}
    except (OSError, subprocess.TimeoutExpired) as exc:
        return {"available": False, "error": str(exc)}

def preflight() -> dict[str, Any]:
    if sys.platform != "linux":
        return {"platform": sys.platform, "supported": False,
                "message": "This backend target requires Linux."}
    tools = {name: shutil.which(name) is not None for name in COMMANDS}
    interfaces = _run(["ip", "-brief", "link"]) if tools["ip"] else {"available": False}
    radios = _run(["iw", "dev"]) if tools["iw"] else {"available": False}
    return {"platform": "linux", "supported": True, "tools": tools,
            "network_interfaces": interfaces, "wireless_interfaces": radios,
            "configuration_applied": False,
            "message": "Read-only preflight completed. No network settings were changed."}

def main() -> int:
    print(json.dumps(preflight(), indent=2))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
