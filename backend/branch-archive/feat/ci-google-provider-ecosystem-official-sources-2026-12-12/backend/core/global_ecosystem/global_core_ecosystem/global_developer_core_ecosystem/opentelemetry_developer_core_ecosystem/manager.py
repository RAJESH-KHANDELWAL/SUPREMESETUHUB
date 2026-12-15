"""Read-only metadata manager for OpenTelemetry Developer CORE."""
import json
from pathlib import Path
class OpentelemetryDeveloperCoreManager:
    def __init__(self): self.metadata=json.loads((Path(__file__).parent/'provider_metadata.json').read_text(encoding='utf-8'))
    def get_metadata(self): return dict(self.metadata)
    def get_status(self): return {'implementation_status':self.metadata['implementation_status'],'live_connection_verified':False}
manager=OpentelemetryDeveloperCoreManager()
