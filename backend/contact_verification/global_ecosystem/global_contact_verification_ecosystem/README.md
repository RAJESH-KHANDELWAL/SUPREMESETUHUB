# Global Contact Verification Ecosystem

## Purpose
Verify ownership of email, mobile/SMS, WhatsApp, and Telegram contact points. A contact value alone is not proof of ownership. Each channel requires a successful, channel-specific challenge.

## Canonical placement
`backend/contact_verification/global_ecosystem/global_contact_verification_ecosystem/`

Do not place this ecosystem under `backend/supreme/`.

## Implemented service contract
- `ContactVerificationService` uses the existing central `DatabaseService`; it does not create a second identity database or generate USR IDs.
- Supports `EMAIL`, `SMS`, `WHATSAPP`, and `TELEGRAM` delivery adapters.
- OTP lifetime: 300 seconds; maximum 5 attempts; maximum 5 issued challenges per user in a 15-minute window.
- OTPs and receipts are stored only as keyed digests. Raw OTPs are passed only to the injected delivery adapter; raw receipts are returned once to the authenticated caller.
- Identity-change receipts are bound to the exact user and exact requested username/email values, expire after 600 seconds, and are single-use.
- A new email address must receive its own email verification challenge; the challenge target must exactly match the new email.
- Receipt consumption and the identity update must use the same `DatabaseService` instance so they commit or roll back together.

## Composition
Create one shared `DatabaseService` instance. Inject it into both `ContactVerificationService` and `UserIdentityService`. Inject a trusted delivery adapter into the contact service and pass that service into the identity facade. Do not instantiate the two services with separate database objects for identity-change flows.

Set `SUPREME_CONTACT_VERIFICATION_PEPPER` in the deployment secret store to a cryptographically random secret of at least 32 characters. Never commit it to Git.

## Not yet production-enabled
- No email/SMS/WhatsApp/Telegram provider credentials or delivery adapters are configured in this repository.
- No HTTP/API endpoints or authenticated controller routes have been wired.
- No live provider delivery, domain verification, webhook validation, or end-to-end tests have been performed.
- Channel-specific verified-contact status and recovery-policy orchestration still require application-level integration.
- Do not tell users that a contact channel is live until its provider and delivery path are configured and tested.

## Security boundaries
- API callers must be authenticated and authorized for the requested user ID.
- Do not log OTPs, receipts, contact targets, pepper values, or provider secrets.
- WhatsApp requires an approved WhatsApp Business Platform integration; a `wa.me` link is not verification.
- Telegram verification requires an explicit user-initiated bot/contact-link flow; a bot cannot discover a user's phone number.
- Keep account authorization, tenant isolation, session revocation, and audit-event ownership in their existing ecosystems.
