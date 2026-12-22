# Global Role Ecosystem

Canonical path: `backend/role/global_ecosystem/global_role_ecosystem/`

Role is a designation/catalog; Access is a separate authorization system. The first system role is **👑 SUPREME OWNER ADMIN 👑**, followed by **👑 OWNER ADMIN 👑**, **🛡️ ADMIN 🛡️**, **⭐ SUPER ADMIN ⭐**, **📊 MANAGER**, **🔰 MODERATOR**, **✍️ EDITOR**, **🧩 CONTRIBUTOR**, **🤝 SUPPORT**, **👁️ VIEWER**, and **👤 GUEST**.

Custom role display names accept Unicode text, uppercase/lowercase letters, digits, spaces, symbols, and emojis (maximum 100 Unicode characters). A custom role has a stable immutable machine ID; changing its display name never changes its permissions. Custom role creation/renaming requires the caller to have `roles.manage`, and the caller cannot grant permissions they do not hold. System roles cannot be renamed or deleted through this manager.

Owner assignments are intentionally pending until the primary registered User ID is confirmed. Reserved profile IDs are not active accounts.
