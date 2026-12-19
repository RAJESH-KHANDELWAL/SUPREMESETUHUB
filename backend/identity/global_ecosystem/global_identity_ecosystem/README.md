# Global Identity Ecosystem

Compatibility package for the canonical person identity implementation in `backend/identity/`.

The canonical naming boundary is `backend/identity/global_ecosystem/global_user_identity_ecosystem/`. Do not create a second identity database, duplicate USR ID generator, or parallel identity service here.

Identity rules: USR ID is permanent; verified email and username identifiers may be changed through their dedicated, audited verification workflows. The actual behavior is considered live only after the canonical services, database migrations, APIs, and tests enforce these rules.
