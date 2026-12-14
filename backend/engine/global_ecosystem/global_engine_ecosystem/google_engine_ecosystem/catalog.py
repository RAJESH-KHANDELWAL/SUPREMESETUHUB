"""Independent ENGINE catalogue for Google; product folders are discovered from the filesystem."""
from pathlib import Path
from .models import EngineDescriptor
PROVIDER = "GOOGLE"
_ROOT = Path(__file__).resolve().parent
CHILD_ECOSYSTEMS = tuple(sorted(
    path.name[len("google_"):-len("_engine_ecosystem")].replace("_", " ").upper()
    for path in _ROOT.iterdir()
    if path.is_dir() and path.name.startswith("google_") and path.name.endswith("_engine_ecosystem") and path.name != "google_provider_engine_ecosystem"
))
CATALOG = (EngineDescriptor("ENGINE-GOOGLE", PROVIDER, PROVIDER, ("LIFECYCLE", "EXECUTION_BOUNDARY")),)
def list_engines():
    return [dict(engine_id=x.engine_id,name=x.name,provider=x.provider,capabilities=list(x.capabilities),metadata=dict(x.metadata)) for x in CATALOG]
