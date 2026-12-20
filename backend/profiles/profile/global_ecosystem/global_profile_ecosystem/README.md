# Global Profile Ecosystem

**Canonical path:** `backend/profiles/profile/global_ecosystem/global_profile_ecosystem/`

## Purpose
Provider-neutral profile architecture for SUPREMESETUHUB. The existing `backend/profiles/` package remains the persistence and application-service layer. This ecosystem defines shared profile capabilities, supported profile categories, validation contracts and readiness metadata.

## Identity rule
- Every person retains one permanent User ID / master identity.
- A person may own multiple profiles and hold multiple roles.
- Each profile has its own Profile ID and links to its owning master identity.
- A profile ID, role ID, organization ID or customer/client ID must never replace the person's permanent User ID.
- A Contact record is not automatically a verified User.

## Initial profile categories
PERSONAL, FAMILY, STUDENT, PROFESSIONAL, EMPLOYEE, FREELANCER, BUSINESS, COMPANY, ORGANIZATION, SHOP, FARM, SERVICE_PROVIDER, CREATOR, NON_PROFIT.

These are profile categories, not permissions or roles. Additional categories require explicit schema and validation review.

## Capability scope
- Profile registry and lifecycle metadata
- Profile type catalog and validation
- Multiple profiles linked to one master identity
- Display name, description, language and location metadata
- Verification and status metadata
- Privacy-aware visibility and consent boundaries
- Profile-to-business / organization references
- Audit and versioning boundaries
- API and dashboard integration contracts

## Architecture boundaries
- Reuse `backend/profiles/model.py` and `backend/profiles/service.py` for profile persistence; do not create a second profile database here.
- Do not generate a second permanent User ID for each profile.
- Authentication, authorization and role assignment remain owned by their respective backend modules.
- Do not expose private profile fields without authorization and consent.
- This package does not claim a production UI, public API, multilingual translation service or live integrations.

## Status
Initial architecture and metadata-validation scaffold. Runtime database integration, API routes, UI, migration of existing profile types and end-to-end tests remain follow-up work.
