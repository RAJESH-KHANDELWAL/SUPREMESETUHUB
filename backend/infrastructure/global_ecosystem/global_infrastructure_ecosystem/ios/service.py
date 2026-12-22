"""Metadata-only iOS infrastructure service; no device operations."""


class IOSService:
    def status(self) -> dict:
        return {
            "domain": "ios",
            "status": "STRUCTURE_READY",
            "platform": "iOS",
            "device_discovery_enabled": False,
            "remote_management_enabled": False,
            "build_signing_enabled": False,
            "provider_operations_enabled": False,
        }
