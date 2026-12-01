# GLOBAL AGRICULTURE FOOD & NATURAL RESOURCES HUMAN ANIMAL CORE ECOSYSTEM

**Ecosystem ID:** GLOBAL-AGRICULTURE-FOOD-NATURAL-RESOURCES-HUMAN-ANIMAL-CORE-ECOSYSTEM  
**API counterpart:** GLOBAL-AGRICULTURE-FOOD-NATURAL-RESOURCES-HUMAN-ANIMAL-API-ECOSYSTEM  
**Version:** 1.2.0

## CORE architecture
The CORE owns the stable 12-domain taxonomy, official-source classifications, institutional crosswalks, standards/framework register, governance metadata, policy classification and dependency metadata. Existing domain IDs remain unchanged.

## Domain package architecture

The 12 stable CORE domains now each have a dedicated package with machine-readable subdomain taxonomy, README, Python manager and PHP metadata facade. The canonical IDs remain in the root domain catalogue. These are repository-owned domain classifications and source crosswalks, not a claim of a universal taxonomy.

## Official-source registers
- official_domain_catalog.py — FAO thematic areas and FAOSTAT statistical domains as distinct classifications.
- institution_standards_catalog.py — 25 official institutions/programmes and 7 international standards/framework records mapped to stable domain IDs.
- OFFICIAL_DOMAIN_INVENTORY.md — human-readable domain, institution and standards inventory.
- manager.py exposes FAO themes, FAOSTAT domains, institution lookup/listing, standards listing and inventory summaries.
- manager.php exposes interoperability metadata.

## Layer boundaries
CORE defines taxonomy and governance. API owns provider catalogues and future adapters. Business/service ecosystems consume stable domain IDs without redefining them. No provider requests, regulatory approvals, licence grants or production-readiness claims are made here.

**Verification:** documentation-linked metadata only; live data and provider connections are not verified.
