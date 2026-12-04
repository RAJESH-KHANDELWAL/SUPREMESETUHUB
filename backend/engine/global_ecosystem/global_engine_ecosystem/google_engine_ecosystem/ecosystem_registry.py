"""Offline registry for engine ecosystem records."""
class EcosystemRegistry:
    def __init__(self): self._entries = {}
    def register(self, record):
        key = record.canonical_id
        if not key or key in self._entries: raise ValueError("missing or duplicate canonical_id")
        self._entries[key] = record
    def get(self, canonical_id): return self._entries.get(canonical_id)
    def list_entries(self): return tuple(self._entries.values())
