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
The Python service owns password verification, session creation, token validation and sign-out. The corresponding API routes call the Python service. The authentication CI exercises the service and HTTP routes using an isolated database. PHP authentication source and PHP tests do not exist in this ecosystem, so the placeholder PHP CI files have been removed. Introduce PHP-specific CI if a real PHP authentication component is implemented.

The backend workflow definitions are stored under the three existing backend workflow paths. GitHub Actions requires an entrypoint under the repository's top-level `.github/workflows/` directory to execute them automatically. No dedicated top-level authentication workflow is currently configured. The backend Python CI entrypoint can be run directly.

## Canonical authentication naming

Use SIGN UP, SIGN IN and SIGN OUT in user-facing interfaces. Use `sign_up`, `sign_in`, and `sign_out` for Python/PHP identifiers and `/sign-up`, `/sign-in`, and `/sign-out` for new API routes. Apply this convention to backend, frontend, WordPress, tests, CI and workflows. Existing login, logout, register, signin and signout interfaces remain compatibility aliases until callers and tests have been migrated and verified. Do not remove compatibility routes or change authentication security semantics as part of a naming-only migration.

## Multi-method authentication architecture (planned)

Canonical operations: SIGN UP, SIGN IN, SIGN OUT. One verified account and master identity may link multiple independently verified credentials. Never link accounts solely on matching email or phone claims.

- Password, email OTP, SMS OTP, authenticator TOTP, QR challenge, hardware security key and WebAuthn passkeys (device-local face/fingerprint; no raw biometrics).
- WhatsApp authentication message OTP and Telegram authentication or verification delivery, subject to official provider eligibility.
- Provider adapters: Google, Apple, Microsoft, Facebook, Instagram, WhatsApp, Telegram, LinkedIn, GitHub, X, Discord, Snapchat, TikTok, Reddit, Pinterest, Yahoo and future eligible providers. Enable only supported, approved authentication flows; OAuth authorization alone is not proof of identity.
- Require verified account linking, replay protection, OTP expiry and attempt limits, OAuth state/PKCE and OIDC nonce where applicable, secure session revocation and audited recovery. Master ID alone is never a credential.
- Keep provider secrets outside the repository. All new providers default disabled until configured and tested. These are planned capabilities, not implemented integrations.
