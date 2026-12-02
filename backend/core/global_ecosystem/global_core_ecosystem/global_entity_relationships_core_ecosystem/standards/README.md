# CORE Technical Standards and API Design References

The machine-readable reference catalog is `catalog.json`; it is loaded by both `manager.py` and `manager.php`.

The current curated catalog contains 14 entries:
- W3C RDF 1.1, OWL 2, SKOS, SHACL, JSON-LD 1.1 and PROV-O
- ISO 17442-1:2020 LEI and ISO 20275:2017 Entity Legal Forms
- Open Ownership BODS 0.4
- IETF RFC 3986 (URI syntax) and RFC 9110 (HTTP semantics)
- GLEIF Level 2 parent-relationship reporting policy
- Google AIP-121 (resource-oriented design) and AIP-191 (API file/directory structure)

The catalog distinguishes normative standards from registry policy and vendor design guidance. Google AIPs are design references, not international standards. GLEIF Level 2 covers defined accounting-consolidating parent relationships, not every ownership or affiliation relationship.

These entries are references, not proof of implementation or conformance. Adoption requires version pinning, jurisdictional applicability review, mapping, test vectors and an explicit conformance profile. The catalog is curated and non-exhaustive.
