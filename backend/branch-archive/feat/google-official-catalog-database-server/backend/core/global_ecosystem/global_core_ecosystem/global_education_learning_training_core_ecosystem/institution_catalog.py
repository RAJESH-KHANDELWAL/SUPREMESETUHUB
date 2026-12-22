"""Education institution and provider-type taxonomy."""
INSTITUTION_TYPES = [
    {
        "id": "early_learning",
        "name": "Early learning and childcare centres"
    },
    {
        "id": "school",
        "name": "Schools and school networks"
    },
    {
        "id": "open_school",
        "name": "Open schooling and home education providers"
    },
    {
        "id": "college",
        "name": "Colleges and undergraduate institutions"
    },
    {
        "id": "university",
        "name": "Universities and research universities"
    },
    {
        "id": "technical",
        "name": "Technical and vocational institutions"
    },
    {
        "id": "professional",
        "name": "Professional and continuing education bodies"
    },
    {
        "id": "research",
        "name": "Research institutes and laboratories"
    },
    {
        "id": "community",
        "name": "Community and adult learning centres"
    },
    {
        "id": "online",
        "name": "Online learning providers and platforms"
    },
    {
        "id": "library",
        "name": "Libraries archives and knowledge centres"
    },
    {
        "id": "employer",
        "name": "Employers and workplace academies"
    },
    {
        "id": "public_authority",
        "name": "Public education authorities and boards"
    },
    {
        "id": "specialist",
        "name": "Specialist and inclusive learning centres"
    }
]
def list_institution_types(): return [dict(x) for x in INSTITUTION_TYPES]
