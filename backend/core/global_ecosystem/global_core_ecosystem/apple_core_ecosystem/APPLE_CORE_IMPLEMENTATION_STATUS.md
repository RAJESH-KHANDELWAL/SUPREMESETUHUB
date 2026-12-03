# Apple Core Implementation Status

**Last source review:** 2026-11-30  
**Canonical offering inventory:** `official_offerings_inventory.json`

## Official offerings master catalogue

- **15 categories and 187 offering-family records** are registered in the Core master catalogue.
- All 187 family packages are direct children of `apple_core_ecosystem/`, following the Google-style provider pattern: `apple_<offering>_core_ecosystem/`.
- 183 family directories were promoted from the previous nested catalogue directory. Four existing direct Core packages (App Store Connect, Apple Pay, Sign in with Apple and StoreKit) are reused to avoid duplicate folder identities.
- Every one of the 187 offering records resolves to a direct Core package with both `manager.py` and `manager.php`.
- The provider-level Python and PHP managers expose category/offering lookup and the Apple → offerings → Core package work map.
- This is a **family-level catalogue**, not an exhaustive enumeration of every hardware SKU, regional plan, Apple app feature, framework symbol, API endpoint, entitlement, third-party app, or private API.
- Country availability, launch/retirement dates, pricing, features and API relationships remain explicitly verification-scoped; catalog presence does not imply universal availability.

## API inventory and technical classification

- The separate Apple API inventory contains **43 documented API, SDK, framework and protocol families**.
- All 43 API-family directories are direct children of `apple_api_ecosystem/`, named `apple_<family>_api_ecosystem/`, and have both `manager.py` and `manager.php`.
- Classifications distinguish REST APIs, OAuth integrations, APNs HTTP/2 provider API, device-management protocol, JavaScript API, native client frameworks, bulk catalogue feeds, CloudKit framework/web services and Apple Pay integration surfaces.
- Core records describe Apple offerings and capabilities; API records describe documented integration surfaces. An offering may map to one or more API families, or to none.
- A catalogue entry does not imply credentials, entitlement, merchant approval, device enrollment, API access, regional availability or live connectivity.

## Current platform lifecycle notes

- Apple announced Apple Business as the consolidated business platform in March 2026. Apple Business Manager, Apple Business Essentials and Apple Business Connect are predecessor services whose capabilities/data transition into Apple Business; do not register them as three independent current platforms without a lifecycle qualifier.
- Apple Business is presented as available in 200+ countries and regions, but specific features vary by region. The India-localized Apple Business page explicitly warns that features and services vary by country or region.
- Apple services and bundles must be evaluated against the country-specific Apple storefront. Do not assume that a global service page proves Indian availability or current subscription eligibility.

## Source register

- Apple India storefront: https://www.apple.com/in/store
- Apple India apps catalogue: https://www.apple.com/in/apps/
- Apple services: https://www.apple.com/in/services/
- Apple Developer technologies: https://developer.apple.com/technologies/
- Apple Developer documentation: https://developer.apple.com/documentation/
- Apple Business (India): https://business.apple.com/hi-in/
- Apple Business launch and migration details: https://www.apple.com/newsroom/2026/03/introducing-apple-business-a-new-all-in-one-platform-for-businesses-of-all-sizes/
- Apple Ads: https://ads.apple.com/
- Apple Education: https://www.apple.com/education/
- Apple Support and repair: https://support.apple.com/en-in/repair

## Validation boundaries

- Python and PHP managers read the same canonical JSON catalogue.
- Structural tests assert 187 Core offering records have direct Python/PHP managers and 43 API families have direct Python/PHP managers.
- Manager status verifies internal inventory counts only. It deliberately reports `live_connection_verified: false` and `api_calls_performed: 0`.
- Official-source presence is not proof that every detail has been independently revalidated. Item-level feature descriptions, launch/retirement dates, pricing, country availability and API linkage remain explicit audit work.
- GitHub CI must validate the changed inventory, Python manager, PHP manager and tests before merge.
