"""GLOBALSETUHUB SUPREME ECOSYSTEM identity registry."""
IDENTITIES = {
    "global_setuhub": {"name": "GLOBALSETUHUB", "module": "backend.supreme.global_setuhub", "ecosystem_module": "backend.supreme.supreme_ecosystem.global_setuhub"},
    "global_setuhub_official": {"name": "GLOBALSETUHUB OFFICIAL", "module": "backend.supreme.global_setuhub_official", "ecosystem_module": "backend.supreme.supreme_ecosystem.global_setuhub_official"},
}

def get_identity(slug):
    item = IDENTITIES.get(slug)
    return item.copy() if item else None
