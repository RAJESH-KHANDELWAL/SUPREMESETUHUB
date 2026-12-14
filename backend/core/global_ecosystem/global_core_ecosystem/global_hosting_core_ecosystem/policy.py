"""Conservative safety policy for Hosting Core provider operations."""
from copy import deepcopy

READ_ONLY_DEFAULT = True
REQUIRE_EXPLICIT_AUTHORIZATION_FOR_PROVISIONING = True
REQUIRE_VERIFIED_PROVIDER_DOCUMENTATION = True


class HostingCorePolicyError(ValueError):
    """Raised when a hosting operation violates a core policy."""


class HostingCorePolicy:
    @staticmethod
    def require_tenant_context(context):
        from .contracts import TenantContext

        if not isinstance(context, TenantContext):
            raise HostingCorePolicyError("TENANT_CONTEXT_REQUIRED")
        context.validate()
        return context

    @staticmethod
    def safe_summary(record):
        if record is None:
            return None
        safe = deepcopy(record)
        for key in ("api_key", "access_token", "refresh_token", "password", "secret", "credentials"):
            safe.pop(key, None)
        safe["live_connection_verified"] = False
        return safe
