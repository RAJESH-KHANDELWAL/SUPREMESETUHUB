"""SUPREME ECOSYSTEM password manager integration policy.

This ecosystem integration exposes policy metadata only. Credential values remain
inside an independently encrypted vault and are never returned by this module.
"""
SERVICE = "SUPREME_OWNER_ADMIN_PASSWORD_MANAGER_ECOSYSTEM"
PARENT_SERVICE = "SUPREME_OWNER_ADMIN_PASSWORD_MANAGER"
INTEGRATION_STATUS = "POLICY_INTEGRATION_ONLY"
RAW_CREDENTIAL_STORAGE = False
PUBLIC_REPOSITORY_CREDENTIALS = False

def status() -> dict:
    return {
        "service": SERVICE,
        "parent_service": PARENT_SERVICE,
        "status": INTEGRATION_STATUS,
        "raw_credential_storage": RAW_CREDENTIAL_STORAGE,
        "public_repository_credentials": PUBLIC_REPOSITORY_CREDENTIALS,
        "vault_unlock_required": True,
    }
