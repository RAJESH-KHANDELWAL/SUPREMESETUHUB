# YOUTAG Team & Dual-App Referral Registry

This directory maintains **one YOUTAG business identity** with two separate app channels.

## Structure

- `manager.py` — read-only registry manager and structural integrity checks.
- `owner_profile.json` — canonical owner profile and owner-supplied app links.
- `team/team_members.json` — the one canonical team roster, with both app links per member.
- `team/README.md` — roster ownership and data-hygiene rules.
- `youtag_wellness_app/` — Wellness Business App-specific identity, documentation and referral-link register.
- `youtag_recharges_app/` — Recharge & Bill Payment App-specific identity, documentation and referral-link register.

## Registration order

1. **Primary:** YOUTAG Wellness Business App (`com.youtagindia.business`).
2. **Secondary:** YOUTAG Recharge & Bill Payment App (`app.youtagindia.com`).

Each member's own Member ID is used in the generated campaign parameter.

## Data ownership and verification

The team roster is stored once under `team/`; the two app folders retain their own app-specific referral-link registers and identity metadata. Do not create duplicate team rosters under each app.

The URLs follow the structure supplied by the owner. A generated URL is **not** proof that YOUTAG's backend recognizes the ID or credits attribution. Every generated member link remains `generated_unverified` until a real test or company-side confirmation verifies attribution.

Do not claim registration, login, referral credit, commission, or account linking from URL construction alone. The manager reads local repository data only; it does not connect to YOUTAG or perform live account operations.

## Data hygiene

- Preserve distinct members even when names match (the two Shubham Sharma records have different IDs).
- Member `13250808` has no confirmed name; keep it null until confirmed.
- Tanisha Rath (`21685207`) and Priti Kumari (`48310189`) are excluded from this curated roster at the owner's request. Their YOUTAG accounts are not deleted.
- Do not infer missing join dates, DOP, or relationships.
- Run the YOUTAG registry tests from the repository root with `python -m unittest backend.test.test_global_youtag_business_core_ecosystem`.
