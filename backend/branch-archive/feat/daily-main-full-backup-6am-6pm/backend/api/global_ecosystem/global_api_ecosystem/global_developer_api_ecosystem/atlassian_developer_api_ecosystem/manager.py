"""Read-only API metadata manager for Atlassian Developer Developer API."""
import json
from pathlib import Path
class AtlassianDeveloperAPIManager:
    def __init__(self): self.metadata=json.loads((Path(__file__).parent/'provider_metadata.json').read_text(encoding='utf-8'))
    def get_metadata(self): return dict(self.metadata)
    def get_status(self): return {'integration_status':'NOT_CONFIGURED','network_calls_enabled':False}
manager=AtlassianDeveloperAPIManager()
