"""Jurisdiction and legal scope metadata manager for CORE."""
from copy import deepcopy

JURISDICTIONS = [
    {
        "code": "GLOBAL",
        "label": "Global / cross-border",
        "scope_note": "International standards and cross-border records; jurisdiction must be explicit per assertion."
    },
    {
        "code": "IN",
        "label": "India",
        "scope_note": "Central law, state law, union territory rules, and competent registries must be modelled separately."
    },
    {
        "code": "IN-RJ",
        "label": "Rajasthan, India",
        "scope_note": "State-level scope; validate state departments and local authorities before enabling integrations."
    },
    {
        "code": "US",
        "label": "United States",
        "scope_note": "Federal, state, tribal and local jurisdiction layers; no single nationwide assumption."
    },
    {
        "code": "GB",
        "label": "United Kingdom",
        "scope_note": "UK-wide and devolved/local scopes where applicable."
    },
    {
        "code": "EU",
        "label": "European Union",
        "scope_note": "EU-level law plus member-state implementation and national registries."
    },
    {
        "code": "UN",
        "label": "United Nations system",
        "scope_note": "International organization and treaty context; not a substitute for national law."
    }
]

class JurisdictionManager:
    def catalog(self): return deepcopy(JURISDICTIONS)
    def status(self): return {"success": True, "component": "jurisdiction", "jurisdiction_reference_count": len(JURISDICTIONS), "read_only": True}

def get_manager(): return JurisdictionManager()
