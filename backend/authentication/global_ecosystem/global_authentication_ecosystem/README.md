# Global Authentication Ecosystem

## Purpose
Sign-up, sign-in, sign-out, credential verification, session issuance, session revocation, and authentication policy. Reuse existing authentication services; do not duplicate identity records.

## Naming and placement
This ecosystem lives directly under `backend/authentication/global_ecosystem/global_authentication_ecosystem/`. Do not place it under `backend/supreme/`.

## Architecture boundaries
- Keep this ecosystem focused on its stated responsibility.
- Integrate with shared user identity and account services through explicit interfaces.
- Do not duplicate USR IDs, credentials, contact-verification records, or tenant authorization logic owned by their respective ecosystems.
- Keep secrets, plaintext passwords, OTP values, and recovery tokens out of source control and audit payloads.
- Add implementation, API contracts, storage, tests, and CI only after inspecting and reusing existing backend components.

## User management

The account model, controller, database connection and service live in `user_management/global_ecosystem/global_user_management_ecosystem/`. Other backend packages can import `User`, `UserController` and `UserService` from `backend.authentication`.

## Implementation status
This README establishes the ecosystem boundary and folder location. It does not claim that production endpoints, database migrations, external providers, or live verification are implemented.
