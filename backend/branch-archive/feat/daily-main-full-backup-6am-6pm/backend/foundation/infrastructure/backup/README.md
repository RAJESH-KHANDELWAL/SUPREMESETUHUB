# SUPREMESETUHUB Daily Repository Backup

This directory documents the automated repository backup system.

## Schedule
- Every day at 06:00 Asia/Kolkata (00:30 UTC).
- Every day at 18:00 Asia/Kolkata (12:30 UTC).
- GitHub Actions cron uses UTC. Scheduled runs can be delayed by GitHub's queue.

## Backup scope
The workflow fetches the complete Git history and available remote branches, then creates:
1. A Git bundle containing fetched refs and full commit history.
2. A source archive of the checked-out repository (excluding Git internals and generated backup output).
3. A JSON manifest with repository identity, main commit, backup timestamp, branch/ref inventory, and recent commit metadata.
4. A SHA-256 checksum file and bundle verification result.

The bundle is the primary recovery artifact. The source archive is a convenient file-level copy.

## Storage and retention
Artifacts are uploaded to GitHub Actions with 90-day retention. Download and store periodic copies outside GitHub (for example, an independently controlled cloud or offline location) for disaster recovery. GitHub Actions artifacts are not a substitute for an independent off-site backup.

## Security and limitations
- No repository secrets, Actions secrets, environment secrets, hosting credentials, or external database contents are exported.
- This backs up Git repository content and fetched refs, not live Hostinger/WordPress/MySQL data.
- GitHub schedule execution is best-effort, not a guaranteed exact-time scheduler.
- A successful run must show bundle verification and artifact upload success.
- The workflow is read-only with respect to repository refs; it does not force-push or delete branches.
