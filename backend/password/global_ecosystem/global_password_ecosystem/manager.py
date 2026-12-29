"""Password hashing and verification via the existing identity provider only."""

def status() -> dict:
    return {"password_storage": False, "password_reset": "authorized_identity_provider", "local_password_verification": False}
