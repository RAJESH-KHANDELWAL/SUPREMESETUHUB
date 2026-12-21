"""Loopback-only read-only HTTP API for Hotspot status and preflight."""
from __future__ import annotations
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import Any, Callable
from manager import preflight

def build_status(config: dict[str, Any], probe: Callable[[], dict[str, Any]] = preflight) -> dict[str, Any]:
    result = probe()
    return {
        "ecosystem": "BACKEND GLOBAL HOTSPOT ECOSYSTEM",
        "mode": "read-only",
        "uplink_mode": config["uplink_mode"],
        "uplink_priority": config["uplink_priority"],
        "access_point": {"interface": config["ap_interface"], "ssid": config["ap_ssid"], "channel": config["ap_channel"]},
        "preflight": result,
        "configuration_applied": False,
    }

def make_handler(config: dict[str, Any]):
    class HotspotHandler(BaseHTTPRequestHandler):
        def _send(self, status: int, payload: dict[str, Any]) -> None:
            body = json.dumps(payload, indent=2).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(body)

        def do_GET(self) -> None:
            if self.path == "/health":
                self._send(200, {"status": "ok", "service": "backend-global-hotspot"})
            elif self.path in {"/api/v1/hotspot/status", "/api/v1/hotspot/preflight"}:
                self._send(200, build_status(config))
            else:
                self._send(404, {"error": "not_found"})

        def do_POST(self) -> None:
            self._send(405, {"error": "method_not_allowed", "message": "Network-changing operations are disabled."})

        def log_message(self, fmt: str, *args: Any) -> None:
            return

    return HotspotHandler

def serve(config: dict[str, Any]) -> None:
    host, port = config["api_host"], config["api_port"]
    server = ThreadingHTTPServer((host, port), make_handler(config))
    print(f"Hotspot API listening on http://{host}:{port}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
