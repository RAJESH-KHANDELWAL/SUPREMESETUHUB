"""Manager for the official-source reference registry."""
from .catalog import get_source, list_sources, source_summary

class OfficialSourceRegistryManager:
    def status(self):
        summary = source_summary()
        return {key: value for key, value in summary.items() if key != "records"}

    def list_sources(self, jurisdiction=None, authority_type=None, domain=None):
        records = list_sources()
        if jurisdiction:
            records = [x for x in records if x["jurisdiction"] == jurisdiction.strip().upper()]
        if authority_type:
            records = [x for x in records if x["authority_type"] == authority_type.strip().upper()]
        if domain:
            records = [x for x in records if x["domain"] == domain.strip().lower()]
        return {"success": True, "count": len(records), "records": records}

    def get_source(self, source_id):
        return get_source(source_id)

_manager = OfficialSourceRegistryManager()
def get_manager():
    return _manager
