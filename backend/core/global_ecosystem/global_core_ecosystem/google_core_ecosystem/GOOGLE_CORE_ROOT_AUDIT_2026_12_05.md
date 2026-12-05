# Google CORE Root Audit — 2026-12-05

## Scope

Audited only `backend/core/global_ecosystem/global_core_ecosystem/google_core_ecosystem/` on `main`. This is a repository structure audit, not a claim about Google's total product count.

## Verified structure counts

| Measure | Count |
|---|---:|
| Direct folders | 234 |
| Direct files | 29 |
| Folders ending in `_core_ecosystem` | 229 |
| Other direct directories | 5 |
| Nested directories inside the CORE root | 1290 |
| Candidate folders containing nested directories | 129 |
| Candidate folders missing at least one manager file | 33 |
| Candidate folders missing `manager.py` | 14 |
| Candidate folders missing `manager.php` | 33 |
| Candidate folders requiring layout/manager review | 162 |

The last count is a union, not a sum: a folder may have both nested directories and a missing manager.

## Important catalogue discrepancy

The checked-in CORE file `official_directory_catalog.py` currently contains **76** exact display-name rows. The separate official-data research catalogue reports **109** unique exact-display-name entries. These snapshots are not yet reconciled to the same source snapshot and counting method.

Neither 76 nor 109 should be silently presented as the canonical total until the underlying official page snapshots, filters, duplicate handling, retrieval dates, and folder mappings are reconciled.

## Folder classification rule

The 229 names ending in `_core_ecosystem` are **product/service candidates**, not 229 verified Google products. Each must be classified before it is counted or expanded:

- Official product
- Official service or platform
- Product family or category
- API / SDK / developer tool
- Shared/internal repository component
- Legacy, renamed, or retired offering
- Duplicate or alias
- Unsupported / unverified candidate

## Required package layout

For every verified product package:

- The product gets its own direct-child folder under the CORE root.
- Product folder contents are direct files only; no nested subdirectories.
- `manager.py` and `manager.php` are required.
- Include product-specific README, manifest, tests, contracts and policy metadata where applicable.
- Preserve imports and compatibility through explicit tests when flattening.
- A manager or manifest must not claim a live connection or executable API capability unless independently implemented and tested.

## Product-wise audit detail

The machine-readable file `google_core_folder_audit_2026_12_05.json` contains every candidate folder, its direct files, nested directory names, and manager/README/manifest flags.

## Known integration blockers observed on MASTER branch

- Google official source sync test failed: source registry exposed 9 entries while the test expected 12 in the run inspected.
- CORE test failed because `backend.server.global_ecosystem.global_server_ecosystem.google_server` could not be imported.
- Central database tests failed through the same missing Google Server module import.
- PHP lint failed in an unrelated Global Entity Relationships API file: `backend/api/global_ecosystem/global_api_ecosystem/global_entity_relationships_api_ecosystem/architecture/relationship_model/manager.php:141`.

These failures are recorded as integration blockers; they are not repaired in this CORE-only audit commit.

## Next work sequence

1. Reconcile the 76-versus-109 official directory catalogue.
2. Classify the 229 candidate folders.
3. Process verified product packages one at a time in separate PRs targeting the MASTER integration branch.
4. Flatten each verified package and validate its managers, imports and tests.
5. Re-run MASTER CI; merge to `main` only after required checks pass.
