# Official Source Registry

This package catalogs issuing authorities and clearly labels non-government aggregators. It is a discovery/reference layer; it does not scrape sites, authenticate users, make legal determinations, or verify a relationship merely because a record exists.

## Current scope
- Global identity and classification references (GLEIF, UN ISIC, UN M49)
- Intergovernmental IP and regional reference systems (WIPO, EU VIES/BRIS)
- National company, tax, securities, IP, financial and insolvency authorities across multiple jurisdictions
- Non-government aggregators explicitly distinguished from official issuing authorities

## Contract
Each record carries a stable source ID, authority type, jurisdiction, domain, identifier system, canonical URL, access method, coverage note and live-connection flag. All live-connection flags are false until independently tested.

## Important limitations
The catalog is curated and non-exhaustive. National coverage is uneven; subnational registries, professional licensing boards, court systems, education/health registries and sector regulators require additional jurisdiction-by-jurisdiction discovery. Access terms, API availability and licensing must be checked before integration.
