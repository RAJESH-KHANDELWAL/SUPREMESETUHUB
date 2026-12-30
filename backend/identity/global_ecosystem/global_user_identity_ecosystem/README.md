# Global User Identity Ecosystem

## Purpose
Own the canonical person identity lifecycle and permanent USR ID.

## Identity rules
- Every person has one permanent, unique USR ID in the format `USR-` plus 16 hexadecimal characters.
- USR ID never changes when the person changes a username or email address.
- Username and email are changeable only through `update_verified_identifiers` after a one-time verification receipt is validated.
- The new email must be verified before it becomes primary.
- Mobile numbers are not globally unique person keys and may be linked according to the identifier-linking policy.
- Personal, business, professional, and organisation account/workspace data remain separate from the person identity.

## Canonical implementation
- USR ID generation and persistence remain in `backend/authentication/global_ecosystem/global_authentication_ecosystem/user_management/global_ecosystem/global_user_management_ecosystem/`.
- This package exposes that canonical service through `service.py`; it does not create a second user table or USR ID generator.
- Direct changes to username/email through the generic `update_user` method are rejected.
- `update_verified_identifiers` fails closed unless a contact-verification receipt validator is injected. The validator must check user binding, intended new values, channel proof, expiry, one-time use, and must not log or expose the receipt.
- Case-insensitive email uniqueness is enforced by the existing database index. Username uniqueness is checked case-insensitively during verified changes; a database-level case-insensitive unique index should be introduced after checking and resolving any existing collisions.

## Ownership boundaries
- Authentication owns login/session flows.
- Username owns username rules and availability.
- Password owns password lifecycle.
- Contact Verification owns channel ownership proof and one-time receipts.
- Account owns Account IDs, memberships, and tenant isolation.
- Forgot owns recovery orchestration.
- Security and Audit own their respective controls and event records.

## Current implementation status
USR ID generation/persistence already exists in `backend/authentication/global_ecosystem/global_authentication_ecosystem/user_management/global_ecosystem/global_user_management_ecosystem/`. The identity service facade and fail-closed verified-change contract are now present. The actual contact-verification receipt issuer/validator, API endpoints, identifier-change audit events, database-level username uniqueness migration, and end-to-end tests are not yet connected. Identifier changes therefore remain disabled until the verification service is integrated.
