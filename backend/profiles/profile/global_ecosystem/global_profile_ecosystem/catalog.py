"""Provider-neutral capability catalog for Global Profile Ecosystem."""

ECOSYSTEM_ID = "global.profile"
ECOSYSTEM_NAME = "Global Profile Ecosystem"
ECOSYSTEM_PATH = "backend/profiles/profile/global_ecosystem/global_profile_ecosystem"
STATUS = "architecture_scaffold"

PROFILE_TYPES = (
    "PERSONAL", "FAMILY", "STUDENT", "PROFESSIONAL", "EMPLOYEE",
    "FREELANCER", "BUSINESS", "COMPANY", "ORGANIZATION", "SHOP",
    "FARM", "SERVICE_PROVIDER", "CREATOR", "NON_PROFIT",
)

CAPABILITIES = (
    "profile_registry", "profile_lifecycle", "multiple_profiles_per_identity",
    "profile_type_validation", "display_metadata", "language_and_location_metadata",
    "verification_metadata", "privacy_and_visibility_boundaries",
    "business_and_organization_references", "audit_boundary",
    "versioning_boundary", "api_integration_contract", "dashboard_integration_contract",
)


def get_catalog() -> dict:
    return {
        "ecosystem_id": ECOSYSTEM_ID,
        "name": ECOSYSTEM_NAME,
        "path": ECOSYSTEM_PATH,
        "status": STATUS,
        "profile_types": list(PROFILE_TYPES),
        "capabilities": list(CAPABILITIES),
        "uses_existing_profile_service": True,
        "production_ready": False,
    }
