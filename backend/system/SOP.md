# SUPREMESETUHUB — Standard Operating Procedure (SOP)

**Full form:** Standard Operating Procedure  
**Hindi meaning:** मानक कार्य-प्रणाली  
**Scope:** Backend repository operations, ecosystem work, CI/CD, testing, security, infrastructure readiness and owner reporting.

## 1. Objective

Ensure that recurring repository and system work is identified early, prepared in advance, performed consistently, checked with evidence, and reported to the owner in writing. The owner should not need to repeat work already documented in the repository.

## 2. Standard operating cycle

### Step 1 — Discover
- Read the latest `main` commit and inspect the relevant current files.
- Review the Master Work List, SOP, issues, pull requests, workflow runs and available alerts.
- Identify missing, duplicate, outdated, failing and blocked work.
- Record the exact paths and commit SHA.

### Step 2 — Classify
- Assign a work ID, priority (P0–P3), status and responsible component.
- Separate facts from assumptions.
- Identify dependencies, risk, permissions, estimated effort and cost.
- Link the item to the relevant ecosystem and acceptance criteria.

### Step 3 — Prepare
- Check existing conventions and official provider documentation.
- Draft a minimal implementation plan and rollback approach.
- Confirm required tests, credentials/access prerequisites and environment.
- Do not invent provider endpoints, credentials, prices, capabilities or production status.

### Step 4 — Execute safely
- Work only within authorized repository and environment permissions.
- Re-check the latest `main` head immediately before writing.
- Avoid duplicate files, unnecessary branches and unrelated changes.
- Keep secrets out of code, commits, logs and reports.
- Stop and request approval for destructive, paid, production, legal or permission-sensitive actions.

### Step 5 — Validate
- Run the relevant syntax, lint, unit, contract, integration and regression checks.
- Validate JSON/YAML/configuration and cross-file references where applicable.
- Inspect the final diff for unrelated changes, secrets and accidental deletions.
- Record exact results. A queued, skipped or unavailable check is not a pass.

### Step 6 — Review and integrate
- Follow the repository's branch protection and review policy.
- Do not bypass required reviews or force-push.
- Merge/deploy only when the configured gates pass and required approvals exist.
- Confirm the resulting commit and branch state.

### Step 7 — Report in writing
- Publish a dated summary with commit SHA, work IDs, file paths and links.
- List completed, pending, blocked, failed and approval-required items separately.
- State whether each item is implemented, tested, deployed or live-connected.
- Give the owner the next required decision in plain language.

## 3. Required status definitions

| Status | Meaning |
|---|---|
| DISCOVER | Current state is being inspected |
| READY | Scope, plan and prerequisites are documented |
| IN PROGRESS | Authorized work is underway |
| BLOCKED | Missing access, dependency, decision or approval |
| VERIFY | Change exists; required checks/evidence are incomplete |
| DONE | Acceptance criteria passed and evidence is recorded |
| DEFERRED | Owner or policy has postponed the work |

## 4. Mandatory safety gates

- **Secrets:** use approved secret storage; never expose values in reports.
- **Permissions:** least privilege; no permission escalation without approval.
- **Data:** preserve backups and tenant boundaries; do not inspect private data beyond authorization.
- **Production:** staging and rollback plan first; owner approval for production changes.
- **Destructive changes:** inventory, impact analysis and approval before delete/move/branch cleanup.
- **External services:** verify official docs, provider terms, regional law, cost and user consent.
- **Automation:** workflows must use minimal token permissions, pinned/verified actions where practical, concurrency controls and bounded timeouts.

## 5. Scheduled review model

Suggested schedule (configure only after workflow review):
- On every pull request: validation and security/quality checks.
- On push to `main`: regression checks and repository status update.
- Daily: lightweight workflow-failure and dependency-alert review.
- Weekly: ecosystem inventory, stale work, technical debt and cost/capacity review.
- Before release: full test, security, backup/restore and rollback checklist.

All schedules use UTC in workflow configuration and must be translated clearly in owner-facing reports if local time is shown.

## 6. Report template

```text
SUPREMESETUHUB SYSTEM WORK REPORT
Review time (UTC):
Branch:
Commit SHA:
Overall status:

COMPLETED
- Work ID:
- Change:
- Evidence / link:

PENDING
- Work ID:
- Priority:
- Next step:

BLOCKED / FAILED
- Work ID:
- Exact reason:
- Evidence:

OWNER APPROVAL REQUIRED
- Decision:
- Risk if delayed:

CHECK SUMMARY
- Passed:
- Failed:
- Skipped / queued:
- Not run:

IMPLEMENTED:
TESTED:
DEPLOYED:
LIVE-CONNECTED:
```

## 7. Acceptance criteria

This SOP is considered operational only when:
1. The Master Work List is maintained.
2. Automated workflows are configured with least-privilege permissions and approved triggers.
3. Tests and scheduled checks actually execute.
4. Reports are generated and delivered to the agreed destination.
5. Failure notifications and owner-approval gates are tested.
6. A dry run proves that the system reports accurately without performing unauthorized actions.

**Important:** Creating this SOP and its work list documents the required process. It does not, by itself, enable autonomous GitHub changes, scheduled execution, email/WhatsApp notifications or production operations.
