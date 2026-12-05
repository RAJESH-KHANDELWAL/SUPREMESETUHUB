# Google CORE Master Integration Plan

## Purpose
This branch is the integration target for Google CORE product-specific pull requests. It is not a direct update to `main`.

## Required product layout
- Each Google product/service that is verified as a CORE product gets its own direct-child directory under this Google CORE root.
- Product directories must not contain nested product directories.
- Keep product-owned files inside that product's directory.
- Preserve `manager.py` and `manager.php` in each applicable product directory.

## Product PR workflow
1. Create one branch and one PR per Google CORE product.
2. Target each product PR to `google-core-master-integration-2026-12-05`.
3. Review the product-only diff, directory structure, imports, contracts, Python/PHP syntax, tests, and CI.
4. Merge only a validated product PR into this integration branch.
5. Run integration validation on this branch.
6. Merge the MASTER PR into `main` only after all required checks pass.

## Scope and evidence
Official Google catalogues and source snapshots are evidence for inventory discovery, not proof that every listed API, SDK, feature, package, documentation page, or integration is a standalone product. Keep these categories distinct and record source URLs and retrieval dates.

## Current product PRs
- #733 Google Drive and Photos (two product folders in one PR; split into separate PRs if independent review is required).
- #734 Google Ad Manager.
- #735 Google Workspace Admin SDK.

## Separate foundation PR
- #732 Google official-source crawl and inventory tooling spans multiple Google layers, so it remains a separate foundation PR rather than being treated as a single CORE product PR.

## Main-branch safety
No product work is considered merged into `main` until the MASTER PR itself is merged. Do not force-push or update `main` directly as part of this workflow.
