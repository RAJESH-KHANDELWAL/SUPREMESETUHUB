# SUPREMESETUHUB Backup System

## 1. Purpose and authority

MAIN is the canonical source of truth. Backups are immutable, timestamped recovery points; they must never automatically overwrite MAIN or mirror a corrupt state over the last known-good copy.

A backup is **successful** only when creation, manifest generation, checksum verification, artifact upload, and restore-readiness checks all pass. A green workflow alone is not proof that the production database, uploads, or external services are recoverable.

## 2. Schedule (India Standard Time)

The existing workflow `.github/workflows/supreme-main-full-backup.yml` schedules:
- 06:00 IST daily (`30 0 * * *` UTC)
- 18:00 IST daily (`30 12 * * *` UTC)
- Manual dispatch for an approved on-demand backup.

The schedule is configured in GitHub Actions. Actual execution is confirmed only by successful run records and retained artifacts.

## 3. Backup layers and responsibilities

| Layer | Responsibility |
|---|---|
| BACKUP | Create full, timestamped repository recovery points |
| REBACKUP | Produce and verify a second independent copy |
| STORAGE | Hold protected, versioned backup objects |
| RESTORAGE | Verify redundant storage copy and retrieval |
| DATABASE | Export database using a consistent, supported database-native method |
| REDATABASE | Verify a separate database copy and restore procedure |
| RECOVERY | Select a known-good recovery point and execute controlled restore |
| RERECOVERY | Validate the recovery point and rehearse restoration |
| RESTORE | Perform the approved restore to the designated target |

These are separate responsibilities, not permission to overwrite MAIN. Keep their implementation and audit trails distinct.

## 4. Repository backup scope

The current full-backup workflow:
- Checks out MAIN with full Git history.
- Fetches remote branches and tags.
- Creates and verifies a Git bundle.
- Creates a source archive without the local `.git` directory.
- Records MAIN commit SHA, refs, run metadata, and scope in a manifest.
- Generates SHA-256 checksums.
- Uploads the artifact to GitHub Actions with 90-day retention.

The Git bundle is the authoritative repository-history recovery object. The source archive is a convenient file-level snapshot. The refs inventory and manifest make the recovery point auditable.

Important scope limits:
- Git LFS pointer files do not include the actual LFS object payloads.
- Submodule repositories are not included automatically.
- GitHub Actions artifacts are not an independent off-site copy and are subject to account/repository access and retention.
- A Git repository backup does not contain the live WordPress database, Hostinger account state, DNS, external object storage, or all user-uploaded production media.
- Secrets and credentials are intentionally excluded; they must be recreated from a controlled secret manager or provider console.

## 5. Required independent copies

The target design requires at least:
1. Primary verified GitHub Actions artifact.
2. Independent encrypted off-site copy in a separately controlled storage account/provider.
3. Separate database-native export and independent copy.
4. Required media/uploads and configuration exports, with secrets excluded.

Use versioning/object-lock or equivalent retention protection where available. Do not configure the secondary destination until its account, bucket/path, encryption, retention, and access permissions are explicitly verified. Never print credentials in logs or commit them to Git.

## 5A. Existing backend implementation status

The repository also contains infrastructure-domain metadata services under `backend/infrastructure/global_ecosystem/global_infrastructure_ecosystem/`:
- `backup/BackupService` records backup metadata in the application database; it does not itself capture repository files, database dumps, or remote objects.
- `rebackup/RebackupService` creates a secondary-copy plan and explicitly does not copy files or contact a provider.
- `storage/StorageService` manages storage metadata; it is not proof of an operational remote object store.
- Recovery, rerecovery, restorage, and redatabase ecosystem managers currently report structural/scaffold readiness, not provider restore capability.

The GitHub Actions workflow is the actual repository snapshot mechanism. Do not confuse metadata records or structural health checks with completed backups.

## 6. Verification gates

For every recovery point:
1. Confirm the expected MAIN commit SHA and timestamp.
2. Verify Git bundle with `git bundle verify`.
3. Recompute SHA-256 and compare with `SHA256SUMS`.
4. Check manifest/ref inventory is present and parseable.
5. Confirm artifact upload completed and artifact has not expired.
6. Confirm independent copy exists and can be retrieved.
7. Run a scheduled restore drill in an isolated location; verify repository checkout, application tests, database integrity, and required media availability.

A missing gate means the recovery point is incomplete and must not be labelled fully recoverable.

## 7. Retention policy

Keep the configured 90-day GitHub artifact retention as the short-term operational copy. The independent storage policy must retain:
- Daily recovery points for at least 30 days.
- Weekly recovery points for at least 12 weeks.
- Monthly recovery points for at least 12 months.

Retention must be applied only after verifying newer recovery points and at least one independent copy. Never prune the only known-good recovery point.

## 8. Failure handling

- A failed backup must alert and remain failed; do not silently continue or label it successful.
- Do not delete the previous known-good backup when a new run fails.
- Retry only after preserving logs and identifying the failure.
- If checksum, manifest, or restore validation fails, quarantine the recovery point.
- Keep an audit record of run ID, commit SHA, artifact ID, checksums, destination, validation result, and operator.

## 9. Recovery-point naming

Use UTC timestamps in filenames and manifests, and display the equivalent IST schedule in reports. Example:
`SUPREMESETUHUB-20261215T003000Z.bundle`

Every recovery point must identify:
- repository and MAIN commit SHA;
- creation time UTC and scheduled slot IST;
- workflow run ID;
- included refs and scope;
- checksums and verification status;
- independent-copy status;
- restore-drill status.

## 10. Operational status

Configured in repository:
- Twice-daily 06:00 / 18:00 IST Git repository backup workflow.
- Git bundle verification, source archive, manifest, SHA-256 file, GitHub artifact upload.
- 90-day GitHub Actions artifact retention.

Not yet proven/configured by this workflow alone:
- Independent off-site replica.
- WordPress/Hostinger database export and restore.
- Uploads/media backup.
- LFS and submodule payload backup.
- Successful isolated end-to-end disaster-recovery drill.

Do not describe the overall system as fully protected until these independent data layers and restore drills are implemented and verified.
