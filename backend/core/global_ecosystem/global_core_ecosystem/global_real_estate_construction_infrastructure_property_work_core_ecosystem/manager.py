"""CORE manager: taxonomy discovery and record validation, not title certification."""
from .catalog import get_catalog, ECOSYSTEM_ID
class RealEstateCoreManager:
    ecosystem_id=ECOSYSTEM_ID
    def catalog(self): return get_catalog()
    def validate_asset_record(self, record):
        errors=[]
        for field in ("id","name","asset_type","jurisdiction","source","verification_status"):
            if not record.get(field): errors.append(f"missing required field: {field}")
        if record.get("asset_type") and record["asset_type"] not in get_catalog()["asset_types"]:
            errors.append("unsupported asset_type")
        if record.get("verification_status") not in (None,"unverified","pending","verified","rejected","expired"):
            errors.append("unsupported verification_status")
        return errors
def get_manager(): return RealEstateCoreManager()
__all__=["RealEstateCoreManager","get_manager"]
