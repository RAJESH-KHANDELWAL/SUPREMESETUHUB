"""Least-privilege policy boundary for Google People Core."""
WRITE_CAPABILITIES = frozenset({"create_contact", "update_contact", "delete_contact"})
ADMIN_CAPABILITIES = frozenset({"manage_directory", "manage_tenant"})


def evaluate(capability: str, *, authorized: bool = False, consent: bool = False) -> dict[str, object]:
    if not authorized:
        return {"allowed": False, "reason": "APPLICATION_AUTHORIZATION_REQUIRED"}
    if capability in ADMIN_CAPABILITIES:
        return {"allowed": False, "reason": "ADMIN_API_NOT_ENABLED_IN_CORE"}
    if capability in WRITE_CAPABILITIES and not consent:
        return {"allowed": False, "reason": "EXPLICIT_USER_CONSENT_REQUIRED"}
    return {"allowed": True, "reason": "CORE_POLICY_PASSED_API_AUTH_STILL_REQUIRED"}
