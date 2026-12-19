# Global User Identity Ecosystem

## Purpose
Own the canonical person identity lifecycle and permanent USR ID.

## Identity rules
- Every person has one permanent, unique USR ID.
- USR ID never changes when the person changes a username or email address.
- Username and email identifiers are changeable only after the required ownership and risk checks.
- New email addresses must be verified before becoming primary; retain an auditable identifier-change history.
- A mobile number may be linked according to the identifier-linking policy and must not be treated as a globally unique person key.
- Identity records are separate from personal, business, professional, and organisation account/workspace data.

## Ownership boundaries
- Identity owns person-level identity and USR ID lifecycle.
- Authentication owns login/session flows.
- Username owns username rules and availability.
- Password owns password lifecycle.
- Contact Verification owns channel ownership verification.
- Account owns Account IDs, memberships, and tenant isolation.
- Forgot owns recovery orchestration.
- Security and Audit own their respective controls and event records.

## Existing implementation
The established identity implementation remains in `backend/identity/`. This ecosystem package documents and organizes that canonical implementation; it must not create a second identity database or generate a second USR ID.

## Implementation status
This package establishes the naming boundary and requirements. Mutable email/username behavior, migrations, APIs, and end-to-end verification must be implemented and tested in the canonical identity services before being considered live.
