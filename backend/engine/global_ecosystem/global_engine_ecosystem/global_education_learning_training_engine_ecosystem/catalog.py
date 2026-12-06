"""Offline provider catalog; entries do not imply live vendor connectivity."""
from .models import EngineDescriptor

CHILD_ECOSYSTEMS = ["education_domains"]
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
