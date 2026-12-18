"""Catalog of adult-relationships domains; entries are not claims of live APIs."""
from .models import EngineDescriptor

CHILD_ECOSYSTEMS = (
    "global_adult_sexual_wellness",
    "global_kamasutra_intimacy",
    "global_love_romance",
    "global_porn_adult_media",
    "global_sexual_health",
)
CATALOG = tuple(
    EngineDescriptor(
        engine_id=f"ENGINE-{item.upper()}",
        name=item.replace("_", " ").title(),
        metadata={"live_connection_verified": False, "execution_mode": "HANDLER_INJECTION"},
    )
    for item in CHILD_ECOSYSTEMS
)

def list_engines() -> list[dict]:
    return [
        {"engine_id": item.engine_id, "name": item.name, "provider": item.provider,
         "capabilities": list(item.capabilities), "metadata": dict(item.metadata)}
        for item in CATALOG
    ]
