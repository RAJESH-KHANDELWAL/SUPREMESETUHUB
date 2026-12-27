"""SUPREME ECOSYSTEM pass manager integration policy.

This module coordinates access-policy metadata only. It is not a credential vault.
"""
SERVICE = "SUPREME_OWNER_ADMIN_PASS_MANAGER_ECOSYSTEM"
PARENT_SERVICE = "SUPREME_OWNER_ADMIN_PASS_MANAGER"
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
