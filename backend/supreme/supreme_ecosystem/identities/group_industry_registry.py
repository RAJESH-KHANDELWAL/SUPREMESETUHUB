"""Khandelwal group and industry identity registry."""
IDENTITIES = {
    "khandelwal_group": {"name":"KHANDELWAL GROUP","module":"backend.supreme.khandelwal_group","ecosystem_module":"backend.supreme.supreme_ecosystem.khandelwal_group"},
    "khandelwal_group_official": {"name":"KHANDELWAL GROUP OFFICIAL","module":"backend.supreme.khandelwal_group_official","ecosystem_module":"backend.supreme.supreme_ecosystem.khandelwal_group_official"},
    "khandelwal_group_and_industry": {"name":"KHANDELWAL GROUP AND INDUSTRY","module":"backend.supreme.khandelwal_group_and_industry","ecosystem_module":"backend.supreme.supreme_ecosystem.khandelwal_group_and_industry"},
    "khandelwal_group_and_industry_official": {"name":"KHANDELWAL GROUP AND INDUSTRY OFFICIAL","module":"backend.supreme.khandelwal_group_and_industry_official","ecosystem_module":"backend.supreme.supreme_ecosystem.khandelwal_group_and_industry_official"},
    "khandelwal_group_and_industries": {"name":"KHANDELWAL GROUP AND INDUSTRIES","module":"backend.supreme.khandelwal_group_and_industries","ecosystem_module":"backend.supreme.supreme_ecosystem.khandelwal_group_and_industries"},
    "khandelwal_group_and_industries_official": {"name":"KHANDELWAL GROUP AND INDUSTRIES OFFICIAL","module":"backend.supreme.khandelwal_group_and_industries_official","ecosystem_module":"backend.supreme.supreme_ecosystem.khandelwal_group_and_industries_official"},
}
def get_identity(slug):
    item = IDENTITIES.get(slug)
    return item.copy() if item else None
