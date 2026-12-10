"""Independent category catalog for GLOBAL AI ENGINE ECOSYSTEM."""
from .models import EngineDescriptor

CATEGORY = "AI"
CATALOG = (
    EngineDescriptor(
        "GLOBAL-AI-ENGINE-ECOSYSTEM",
        "GLOBAL AI ENGINE ECOSYSTEM",
        "GLOBAL AI",
        ("LIFECYCLE", "EXECUTION_BOUNDARY"),
    ),
)


def list_engines():
    return [
        {
            "engine_id": item.engine_id,
            "name": item.name,
            "provider": item.provider,
            "capabilities": list(item.capabilities),
            "metadata": dict(item.metadata),
        }
        for item in CATALOG
    ]


__all__ = ["CATEGORY", "CATALOG", "list_engines"]
