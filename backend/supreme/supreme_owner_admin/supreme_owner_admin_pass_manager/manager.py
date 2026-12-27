"""SUPREME Owner Admin Pass Manager — secure-vault policy entry point.

Pass Manager is a companion access-management module, not a password store.
Never commit raw credentials, tokens, PINs, or recovery codes to this repository.
"""
SERVICE = "SUPREME_OWNER_ADMIN_PASS_MANAGER"
STORAGE_BOUNDARY = "EXTERNAL_ENCRYPTED_VAULT"
RAW_CREDENTIAL_STORAGE = False
PUBLIC_REPOSITORY_CREDENTIALS = False
VAULT_UNLOCK_REQUIRED = True

def status() -> dict:
    return {
        "service": SERVICE,
        "status": "POLICY_ENTRY_POINT_ONLY",
        "storage_boundary": STORAGE_BOUNDARY,
        "raw_credential_storage": RAW_CREDENTIAL_STORAGE,
        "public_repository_credentials": PUBLIC_REPOSITORY_CREDENTIALS,
        "vault_unlock_required": VAULT_UNLOCK_REQUIRED,
        "credential_recovery": "USE_THE_ORIGINAL_PROVIDER_RECOVERY_FLOW",
    }
