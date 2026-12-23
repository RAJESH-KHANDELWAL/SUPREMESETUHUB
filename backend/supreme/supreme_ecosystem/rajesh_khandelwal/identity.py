"""👑 RAJESH KHANDELWAL 👑 identity registry metadata; IDs are internal SUPREME registry IDs, not third-party platform IDs."""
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
    "slug": "rajesh_khandelwal",
    "display_name": "👑 RAJESH KHANDELWAL 👑",
    "username": "RAJESHKHANDELWAL",
    "domain_name": "rajeshkhandelwalofficial.com",
    "domain_status": "CONFIGURED_METADATA_UNVERIFIED",
    "user_id": "supreme-user-rajesh_khandelwal",
    "company_id": "supreme-company-khandelwal-group",
    "business_id": "supreme-business-khandelwal-group",
    "profile_id": "supreme-profile-rajesh_khandelwal",
    "page_id": "supreme-page-rajesh_khandelwal",
    "channel_id": "supreme-channel-rajesh_khandelwal",
    "community_id": "supreme-community-rajesh_khandelwal",
    "group_id": "supreme-group-rajesh_khandelwal",
    "scope": "SUPREME_ECOSYSTEM",
    "status": "INTERNAL_REGISTRY_ID_ASSIGNED_EXTERNAL_IDS_UNVERIFIED",
    "tagline": "GLOBAL BUSINESS COACH | INDEPENDENT BUSINESS CONSULTANT",
    "profile_images": PROFILE_IMAGES,
}

def get_identity() -> dict:
    return IDENTITY.copy()
