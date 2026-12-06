"""Offline provider catalog; entries do not imply live vendor connectivity."""
from .models import EngineDescriptor

CHILD_ECOSYSTEMS = ["copernicus_sentinel_hub","eurostat_sdmx","faostat","gbif","nasa_power","noaa_ncei_climate","oecd_sdmx","un_comtrade","usda_fooddata_central","usda_nass_quick_stats","usgs_water_data","wapor","who_gho","world_bank_indicators"]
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
