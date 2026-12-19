# Global User Ecosystem

Purpose: backend-wide user boundary for registration, permanent User ID lifecycle, profiles, and user services.

The canonical implementation remains in `backend/users/`. This ecosystem package re-exports the canonical model and service. User IDs follow `USR-` plus 16 uppercase hexadecimal characters. Username and email are immutable; email uniqueness is enforced case-insensitively by a database unique index.

The `profiles.json` file reserves permanent IDs for the four owner-controlled profile handles. These are reserved profile identifiers, not completed login accounts: account activation still requires the normal registration credentials and database registration flow.
