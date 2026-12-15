# UN ISIC Rev.4 — API reference adapter

This package defines the API-facing adapter boundary for the CORE-owned UN ISIC Rev.4 reference classification.

## Ownership
- Canonical classification records and lookup semantics: CORE/reference_classifications/isic_rev4/
- API responsibility: controlled read-only exposure, request validation, pagination and response shaping when an HTTP route is implemented.
- API must not maintain a second canonical copy of the classification.

## Source
United Nations Statistics Division (UNSD), ISIC Revision 4, broad structure: 21 sections A–U.
- https://unstats.un.org/unsd/classifications/business-trade/desc/ISIC_Rev_4_publication/ISIC_Rev_4_publication.pdf
- https://unstats.un.org/unsd/classifications/unsdclassifications

## Status
Adapter contract only. This package does not claim that an HTTP endpoint, authentication, authorization, persistence, or live external connection is enabled. Existing 36 relationship-domain categories remain preserved and separate from this activity classification.
