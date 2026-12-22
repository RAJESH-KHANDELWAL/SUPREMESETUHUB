"""WebPress, CodeSetuHub and WebSetuHub identity registry."""
IDENTITIES = {
    "webpress": {"name": "WEBPRESS", "module": "backend.supreme.webpress", "ecosystem_module": "backend.supreme.supreme_ecosystem.webpress"},
    "webpress_official": {"name": "WEBPRESS OFFICIAL", "module": "backend.supreme.webpress_official", "ecosystem_module": "backend.supreme.supreme_ecosystem.webpress_official"},
    "codesetuhub": {"name": "CODESETUHUB", "module": "backend.supreme.codesetuhub", "ecosystem_module": "backend.supreme.supreme_ecosystem.codesetuhub"},
    "codesetuhub_official": {"name": "CODESETUHUB OFFICIAL", "module": "backend.supreme.codesetuhub_official", "ecosystem_module": "backend.supreme.supreme_ecosystem.codesetuhub_official"},
    "websetuhub": {"name": "WEBSETUHUB", "module": "backend.supreme.websetuhub", "ecosystem_module": "backend.supreme.supreme_ecosystem.websetuhub"},
    "websetuhub_official": {"name": "WEBSETUHUB OFFICIAL", "module": "backend.supreme.websetuhub_official", "ecosystem_module": "backend.supreme.supreme_ecosystem.websetuhub_official"},
}

def get_identity(slug):
    item = IDENTITIES.get(slug)
    return item.copy() if item else None
