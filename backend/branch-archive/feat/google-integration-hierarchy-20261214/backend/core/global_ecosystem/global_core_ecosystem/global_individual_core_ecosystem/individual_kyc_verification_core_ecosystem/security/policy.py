"""Security policy defaults for individual kyc verification."""
MODULE_ID = "individual_kyc_verification"
DEFAULT_POLICY = {"deny_by_default": True, "audit_required": True, "external_access": False}
