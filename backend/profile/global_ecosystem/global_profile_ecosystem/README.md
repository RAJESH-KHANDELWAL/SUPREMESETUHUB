# Global Profile Ecosystem

**Canonical path:** `backend/profile/global_ecosystem/global_profile_ecosystem/`

## Purpose
Provider-neutral profile architecture for SUPREMESETUHUB. The singular `backend/profile/` package owns the profile model, persistence service and application controller. This ecosystem defines shared profile capabilities, supported profile categories, validation contracts and readiness metadata.

## Identity rule
- Every person retains one permanent User ID / master identity.
- A person may own multiple profiles and hold multiple roles.
- Each profile has its own Profile ID and links to its owning master identity.
- A profile ID, role ID, organization ID or customer/client ID must never replace the person's permanent User ID.
- A contact record is not automatically a verified User.

## Initial profile categories
PERSONAL, FAMILY, STUDENT, PROFESSIONAL, EMPLOYEE, FREELANCER, BUSINESS, COMPANY, ORGANIZATION, SHOP, FARM, SERVICE_PROVIDER, CREATOR, NON_PROFIT.

These are profile categories, not permissions or roles. Additional categories require explicit schema and validation review.

## Current implementation
- Profile model: `backend/profile/model.py`
- SQLite persistence and CRUD service: `backend/profile/service.py`
- Application controller: `backend/profile/controller.py`
- Protected API module: `backend/api/profiles.py`
- API resource prefix: `/profiles` (plural REST resource name; this does not change the singular Python package path).
- Shared database provider: `backend/database/service.py`
- Category catalog and metadata validation: this ecosystem's `catalog.py` and `manager.py`.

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

## Architecture and security boundaries
- Reuse the central `DatabaseService`; do not create a second profile database.
- The current profile table stores `master_id` as a required identity reference, but a database-level foreign key to the canonical User registry and strict `USR-` ID validation still need to be integrated.
- The current API router is restricted to the admin dependency. Replace this with owner-scoped authorization before enabling ordinary user access.
- Authentication, authorization and role assignment remain owned by their respective backend modules.
- Do not expose private profile fields without authorization and consent.
- Profile categories are not roles, permissions, or proof of identity.

## Readiness
The package, persistence service, controller and protected CRUD API are wired. Regression tests have been added but have not yet been confirmed passing in GitHub Actions. Public user-facing access, canonical User ID foreign-key enforcement, consent/visibility controls, audit history, search/discovery, UI/dashboard integration and production security review remain incomplete. This is not yet a production-ready universal profile platform.
