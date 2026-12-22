"""Metadata-only Operating System infrastructure service; no host probing or mutation."""


class OSService:
    def status(self) -> dict:
        return {
            "domain": "operating_system",
            "status": "STRUCTURE_READY",
            "platform_neutral": True,
            "host_probing_enabled": False,
            "remote_management_enabled": False,
            "provider_operations_enabled": False,
        }
