"""Offline registry for Google Cloud catalog records."""
class CloudRegistry:
    def __init__(self): self._entries = {}
    def register(self, record):
        if not record.canonical_id or record.canonical_id in self._entries: raise ValueError("missing or duplicate canonical_id")
        self._entries[record.canonical_id] = record
    def get(self, canonical_id): return self._entries.get(canonical_id)
    def list_entries(self): return tuple(self._entries.values())
