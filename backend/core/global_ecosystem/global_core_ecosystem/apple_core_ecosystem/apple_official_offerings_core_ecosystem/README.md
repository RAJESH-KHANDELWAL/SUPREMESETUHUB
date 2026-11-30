# Apple Official Offerings Core Ecosystem

This package is the canonical Apple-wide offering-family catalogue used by Apple Core.

## Scope

The JSON inventory groups official Apple offerings into 15 domains and currently records 187 family-level entries. It includes consumer and professional hardware, operating systems, developer tools and languages, frameworks, apps, services, commerce, identity/security/privacy, education, business/enterprise, support, AI/silicon, cross-device capabilities, and advertising/business discovery.

This is a broad family catalogue, not an exhaustive list of every hardware SKU, country-specific plan, app feature, framework symbol, API endpoint, entitlement, or third-party App Store app.

## Folder structure

Each of the 187 offering-family records has its own direct child package named `apple_<offering_slug>_core_ecosystem/`, containing both `manager.py` and `manager.php`. These are Core metadata managers, not API clients.

## Files

- `official_offerings_inventory.json` — canonical source-of-truth inventory and source register.
- `manager.py` — Python category/offering discovery and lookup.
- `manager.php` — PHP parity implementation.

## Manager contract

- `list_inventory()` — full source inventory.
- `list_categories()` — all 15 categories.
- `get_category(category_id)` — one category or `None`.
- `list_offerings(category_id=None)` — all entries or entries in one category.
- `get_offering(offering_id)` — one entry or `None`.
- `status()` — count consistency; always reports no live Apple connection and zero API calls.

## Core/API boundary

Core records what Apple offers and the capability/product family it represents. The separate Apple API ecosystem records documented integration surfaces. An offering can have no API, one API, or several APIs. A framework is not automatically a REST API; API kind and transport must come from the official API documentation.

## Regional and lifecycle controls

Country/region availability, launch/retirement state, pricing, subscription eligibility, entitlements, and feature support must be checked against the linked official source before implementation. Apple Business is the current consolidated business platform; Apple Business Manager, Apple Business Essentials, and Apple Business Connect are predecessor names/capabilities and must not be counted as independent current platforms without lifecycle context.
