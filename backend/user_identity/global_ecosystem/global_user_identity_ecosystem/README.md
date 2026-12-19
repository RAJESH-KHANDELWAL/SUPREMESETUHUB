# Global User Identity Ecosystem

## Purpose
Permanent person identity, immutable USR ID, verified email identifiers, and identity lifecycle. Email changes must not change the USR ID.

## Naming and placement
This ecosystem lives directly under `backend/user_identity/global_ecosystem/global_user_identity_ecosystem/`. Do not place it under `backend/supreme/`.

## Architecture boundaries
- Keep this ecosystem focused on its stated responsibility.
- Integrate with shared user identity and account services through explicit interfaces.
- Do not duplicate USR IDs, credentials, contact-verification records, or tenant authorization logic owned by their respective ecosystems.
- Keep secrets, plaintext passwords, OTP values, and recovery tokens out of source control and audit payloads.
- Add implementation, API contracts, storage, tests, and CI only after inspecting and reusing existing backend components.

## Implementation status
This README establishes the ecosystem boundary and folder location. It does not claim that production endpoints, database migrations, external providers, or live verification are implemented.
