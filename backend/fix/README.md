# FIX branch archive

This directory preserves complete repository-tree snapshots of FIX branches, each under its own folder. These snapshots are isolated archival copies, not active production code and not merged into the normal backend runtime.

## Complete branch-tree snapshots verified

- `abelohost-domain-core-singular-folders`
- `acme-domain-core-singular-folders`
- `adobe-core-align-google-core`
- `adobe-storage-ecosystem-scope`
- `adult-industry-api-folder-naming`
- `afilias-domain-core-singular-folders`
- `afraid-domain-core-singular-folders`
- `android-workflow-ecosystem-tests`
- `backend-android-workflow-path`
- `backend-foundation-domain-paths`
- `backend-foundation-infrastructure-scaffold`
- `backend-foundation-part-01-backup`
- `backend-foundation-test-suites`

## Additional partial preservation

- `google-server-domain-contract-2026-12-10/`: 8 test paths preserved from the branch; this is not a complete branch-tree snapshot yet.

## Safety rule

A source branch must not be deleted until its full snapshot is verified, open pull requests and dependencies are checked, and the owner explicitly approves deletion.

## Verified archive progress (2026-12-15)

- Complete branch-tree snapshots preserved under this folder: 37.
- The full FIX branch inventory previously returned 150 branches; 113 remain unarchived as full trees.
- Some very large tree insertions timed out at GitHub's tree API and are not counted as complete.
- Audit sampling found `fix/ci-python-syntax-registry-tests` has four compared files byte-for-byte identical to MAIN. These are archive-only duplicates; no active merge is needed.
- `fix/cohere-provider-folder-file-system` has identical sampled provider files but a differing README; full 24-file review remains pending.
- `fix/crm-dashboard-public-assets` contains differing CRM/API files and is not approved for merge; tests and full review remain pending.
- Do not delete source branches until every branch has a verified snapshot, PR/dependency review, and final audit.
