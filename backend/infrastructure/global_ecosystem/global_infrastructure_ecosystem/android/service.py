"""Metadata-only Android infrastructure service; no device operations."""


class AndroidService:
    def status(self) -> dict:
        return {
            "domain": "android",
            "status": "STRUCTURE_READY",
            "platform": "Android",
            "device_discovery_enabled": False,
            "remote_management_enabled": False,
            "provider_operations_enabled": False,
        }
