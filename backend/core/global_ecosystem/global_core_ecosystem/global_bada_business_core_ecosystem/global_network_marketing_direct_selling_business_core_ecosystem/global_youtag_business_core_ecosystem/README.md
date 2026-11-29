# YOUTAG Team & Dual-App Referral Registry

This directory maintains one YOUTAG business identity with two separate app channels.

## Registration order
1. **Primary:** YOUTAG Wellness Business App (`com.youtagindia.business`) — use the member's own Member ID in the campaign parameter.
2. **Secondary:** YOUTAG Recharge & Bill Payment App (`app.youtagindia.com`) — use the same member's own Member ID in the campaign parameter.

## Data files
- `owner_profile.json`: Rajesh Khandelwal's owner profile and both owner-supplied links.
- `team/team_members.json`: team roster, owner-supplied relationships, available join/DOP details, and both generated app URLs for each member.

## Referral URL construction and verification
The URLs follow the exact structure supplied by the owner, replacing only the package ID and `utm_campaign` Member ID. A generated URL is **not** proof that YOUTAG's backend recognizes that ID for both apps. Every generated member link is marked `generated_unverified` until a real test or company-side confirmation verifies attribution.

Do not claim registration, login, referral credit, commission, or account linking from URL construction alone. Keep the Wellness app first in the user journey; show the Recharge app second.

## Data hygiene
- Preserve distinct members even when names match (the two Shubham Sharma records have different IDs).
- Member `13250808` has no confirmed name in the supplied text; keep the name null until confirmed.
- Tanisha Rath (`21685207`) and Priti Kumari (`48310189`) are excluded from this curated roster at the owner's request. Their YOUTAG accounts are not deleted.
- Do not infer missing join dates, DOP, or relationships.
