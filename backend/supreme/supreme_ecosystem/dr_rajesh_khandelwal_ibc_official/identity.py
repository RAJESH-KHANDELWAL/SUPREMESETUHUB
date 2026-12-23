"""👑 DR RAJESH KHANDELWAL IBC OFFICIAL 👑 identity registry metadata; IDs are internal SUPREME registry IDs, not third-party platform IDs."""
PROFILE_IMAGES = [
    {
        "media_id": 6616,
        "url": "https://drrajeshkhandelwalibc.com/wp-content/uploads/2026/07/DR-RAJESH-KHANDELWAL-IBC-K1-1.jpg",
        "role": "primary"
    },
    {
        "media_id": 3119,
        "url": "https://rajeshkhandelwalofficial.com/wp-content/uploads/2026/05/DR-RAJESH-KHANDELWAL-IBC-K1.jpg",
        "role": "additional"
    },
    {
        "media_id": 3014,
        "url": "https://rajeshkhandelwalofficial.com/wp-content/uploads/2026/04/DR-RAJESH-KHANDELWAL-IBC-K1-1.jpg",
        "role": "additional"
    },
    {
        "media_id": 1882,
        "url": "https://drrajeshkhandelwalibc.com/wp-content/uploads/2026/03/DR-RAJESH-KHANDELWAL-IBC-K1-3.jpg",
        "role": "additional"
    }
]
IDENTITY = {
    "slug": "dr_rajesh_khandelwal_ibc_official",
    "profile_images": PROFILE_IMAGES,
    "display_name": "👑 DR RAJESH KHANDELWAL IBC OFFICIAL 👑",
    "username": "DRRAJESHKHANDELWALIBCOFFICIAL",
    "domain_name": "drrajeshkhandelwalibc.com",
    "domain_status": "CONFIGURED_METADATA_UNVERIFIED",
    "user_id": "supreme-user-dr_rajesh_khandelwal_ibc_official",
    "company_id": "supreme-company-khandelwal-group",
    "business_id": "supreme-business-khandelwal-group",
    "profile_id": "supreme-profile-dr_rajesh_khandelwal_ibc_official",
    "page_id": "supreme-page-dr_rajesh_khandelwal_ibc_official",
    "channel_id": "supreme-channel-dr_rajesh_khandelwal_ibc_official",
    "community_id": "supreme-community-dr_rajesh_khandelwal_ibc_official",
    "group_id": "supreme-group-dr_rajesh_khandelwal_ibc_official",
    "scope": "SUPREME_ECOSYSTEM",
    "status": "INTERNAL_REGISTRY_ID_ASSIGNED_EXTERNAL_IDS_UNVERIFIED",
    "tagline": "GLOBAL BUSINESS COACH | BUSINESS ADVISOR",
}

def get_identity() -> dict:
    return IDENTITY.copy()
