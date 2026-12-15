# UN ISIC Rev.4 — CORE reference classification

This package provides a source-linked reference classification of economic activities for entity-domain mapping. It is an external classification reference, not a complete universal taxonomy of all entities or relationships.

## Canonical source
- Custodian: United Nations Statistics Division (UNSD)
- Classification: International Standard Industrial Classification of All Economic Activities, Revision 4
- Official broad structure: 21 sections (A–U)
- Official source: https://unstats.un.org/unsd/classifications/business-trade/desc/ISIC_Rev_4_publication/ISIC_Rev_4_publication.pdf
- Official classification page: https://unstats.un.org/unsd/classifications/unsdclassifications

## Ownership and use
CORE owns the canonical local reference data and exposes read-only lookup functions. API may expose this data through a controlled read-only adapter; it must not create a competing taxonomy. Existing 36 entity-relationship categories remain unchanged and are not replaced by ISIC sections.

## Coverage
The manager includes all 21 broad sections and their official division ranges. It does not yet enumerate every division, group or class. Detailed expansion must be transcribed and validated against the official UNSD publication before being marked complete.

## Status
REFERENCE_DATA_CURATED. No official endorsement of this repository's entity/relationship taxonomy is implied. ISIC classifies productive economic activities, not legal entities, ownership links, personal relationships or every possible relationship predicate.
