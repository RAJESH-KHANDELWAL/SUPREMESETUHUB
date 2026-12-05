"""Application authorization policy; it does not replace Google-side permissions."""
DESTRUCTIVE = {"delete", "publish", "billing", "admin", "write"}


def evaluate(capability: str, authorized: bool = False, consent: bool = False) -> dict:
    if not authorized:
        return {"allowed": False, "reason": "APPLICATION_AUTHORIZATION_REQUIRED"}
    if capability in DESTRUCTIVE and not consent:
        return {"allowed": False, "reason": "EXPLICIT_CONSENT_REQUIRED"}
    return {"allowed": True, "reason": "APPLICATION_LAYER_AUTHORIZED"}
