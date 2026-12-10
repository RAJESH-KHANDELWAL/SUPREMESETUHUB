"""Independent catalog metadata for the cultural knowledge ENGINE."""
from .models import EngineDescriptor

CATALOG = (
    EngineDescriptor(
        engine_id="ENGINE-GLOBAL-CULTURAL-KNOWLEDGE",
        name="Global Cultural Knowledge Engine",
        metadata={"live_connection_verified": False, "corpus_status": "IN_PROGRESS"},
    ),
)

def list_engines() -> list[dict]:
    return [
        {"engine_id": item.engine_id, "name": item.name, "provider": item.provider,
         "capabilities": list(item.capabilities), "metadata": dict(item.metadata)}
        for item in CATALOG
    ]
