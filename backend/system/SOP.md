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


## 8. SUPREMESETUHUB platform and user-space operating requirements

This section tracks the product requirements for the SUPREMESETUHUB main foundation and its independently managed user spaces. These are requirements to design, implement and verify; they must not be reported as live features until evidence exists.

### 8.1 Confirmed product rules
- SUPREMESETUHUB remains the platform's main foundation and central owner-controlled system.
- Each eligible user receives **one free space only**, with a **46 GB platform storage quota**.
- Additional spaces are paid purchases; do not create multiple free spaces for one user.
- The introductory free period is **one year**, not lifetime. Monthly and yearly paid plans are in scope; a lifetime plan is not currently planned.
- Payments must support customers in Bharat and the Global World, subject to supported gateways, currencies, tax and compliance checks.
- Users may manage their own space, work/business, team, roles and permissions independently. Buying a space does not transfer ownership of the SUPREMESETUHUB platform.
- Users may use their own brand, logo, colors and custom domain (after verification and technical setup).
- Users may build websites/software/apps themselves or use platform tools, and may sell products/services through their spaces.
- Space transfer/resale and storage resale are requested features; implement only with verified ownership transfer, billing, audit history, capacity checks and applicable policy controls.
- Users should be able to export and back up their own data; platform-managed backup and restore must also be implemented and tested.
- The platform should automate subscription billing, entitlements, quota allocation/metering, renewals, invoices and eligible commissions rather than requiring manual per-user administration.
- Referral, affiliate, direct-selling and reseller commissions must be tied to genuine product/service transactions with transparent terms; prohibit recruitment-only rewards and obtain legal review for applicable markets.

### 8.2 Gmail identity and storage distinction — decision required
- Record Gmail address as a possible sign-in/identity method only after the authentication design is approved.
- The 46 GB requirement currently means a **platform-managed quota for the user's one free SUPREMESETUHUB space**.
- Do not claim that SUPREMESETUHUB can increase the user's actual Gmail mailbox quota or Google Drive quota. Those are separate Google services and require supported Google products, APIs, permissions and commercial terms.
- Before implementation, obtain owner confirmation whether Gmail is only the login identifier, whether Google sign-in is required, or whether a supported Google storage integration is intended.
- Never request or store a user's Gmail password. Use a supported OAuth flow and least-privilege scopes if Google integration is approved.

### 8.3 Required implementation sequence
1. Finalize product decisions and unresolved owner questions; record them in the decision register.
2. Define tenant/space identity, unique system ID, display name, ownership and one-free-space enforcement.
3. Design authentication, email verification and optional Google OAuth without collecting provider passwords.
4. Design subscription plans, one-year free entitlement, monthly/yearly billing, payment gateway integration and webhook verification.
5. Build storage quota service for the 46 GB free allocation, paid add-on capacity, usage metering, quota enforcement and alerts.
6. Build additional-space purchase and lifecycle management.
7. Build space transfer/resale workflow with identity checks, seller/buyer consent, payment settlement, data handover and audit logs.
8. Build storage marketplace/reseller workflow with actual capacity reservation, allocation, commission ledger and refund/reversal handling.
9. Build tenant-isolated dashboard for billing, storage, team, customers, reports and settings.
10. Implement white-label branding, custom-domain verification, TLS and tenant routing.
11. Implement export, scheduled backups, restore tests, retention and deletion controls.
12. Implement product/service sales, affiliate/referral/direct-selling/reseller accounting and compliance controls.
13. Add unit, integration, security, billing, quota, tenancy and recovery tests; verify staging before any production launch.
14. Publish an evidence-based readiness report and clearly separate designed, implemented, tested, deployed and live-connected features.

### 8.4 Operating controls
- Enforce one free space per verified account using a server-side entitlement rule, not a client-side check.
- Treat 46 GB as a quota allocation; physical storage capacity, redundancy and cost must be capacity-planned.
- Never promise unlimited or guaranteed capacity beyond actual infrastructure and provider commitments.
- Billing webhooks must be authenticated, idempotent and auditable; reconcile payments and entitlements.
- Storage usage and reseller commissions must be derived from verified records, not user-submitted claims.
- Tenant data must remain isolated. Provide explicit access controls, export, retention and deletion policies.
- Do not activate paid plans, live payments, Google integrations, resale, or production data migration without the required owner approvals and tests.


## 9. Complete repository system scope — current, ongoing and future work

The SOP governs **all work in the SUPREMESETUHUB GitHub repository**, not only the user's free-space product. The system must use the complete catalog at `backend/system/SYSTEM_WORK_CATALOG.md` and the execution register at `backend/system/MASTER_WORK_LIST.md`.

The governed scope includes:
- Repository structure, backend foundation and the five layers: API, CORE, ENGINE, DATABASE and STORAGE.
- Servers, operating systems, VPS, hosting, cloud, containers, infrastructure, network, WiFi, VPN, DNS, domains and CDN.
- Software, code platform, CMS, websites, web applications, Android/iOS mobile apps and desktop applications.
- AI, automation, agents, workflows, APIs, SDKs, MCP and third-party provider integrations.
- Identity, Gmail/Google sign-in decisions, email, communications, security, permissions and privacy.
- Database, storage, 46 GB user-space quota, backups, recovery, analytics and reporting.
- CodeSetuHub, WebPress, WebSetuHub and GlobalSetuHub as separately owned product ecosystems with shared-service boundaries.
- Business, work, jobs, CRM, teams, commerce, payments, subscriptions, storage/space resale and user dashboards.
- Global sector/domain ecosystems, legal/compliance, customer support, monitoring, CI/CD, testing and release operations.

### 9.1 How the system must handle work
1. **Existing work:** inspect code, documentation, workflows, issues and PRs; record what already exists and its evidence.
2. **Currently running work:** identify active commits, open PRs, queued/running/failed workflows and blocked dependencies; report exact links and current states.
3. **Unfinished work:** identify missing tests, incomplete modules, failed checks, unmerged changes, unresolved decisions and legacy/duplicate paths.
4. **Future work:** capture approved requirements in the catalog and work register with dependencies and acceptance criteria.
5. **Execution:** prioritize critical failures and dependency foundations before feature expansion; make minimal reviewable changes.
6. **Verification:** test the actual implementation. A catalog entry, folder, README or workflow definition is not proof of a working service.
7. **Reporting:** provide one consolidated report that separates completed, active, failed, blocked and planned work.

### 9.2 Canonical system documents
- Complete scope and domain inventory: `backend/system/SYSTEM_WORK_CATALOG.md`.
- Work IDs, priorities, execution status and owner decisions: `backend/system/MASTER_WORK_LIST.md`.
- Operating process, safety gates and report format: `backend/system/SOP.md`.

Do not create another competing master list. Update these canonical documents and link related source files, issues, PRs and workflow runs.

### 9.3 Priority of work
- P0: active security incident, exposed secret, data loss or critical live outage.
- P1: failing main-branch checks, broken core/backend contracts, failed backup/restore or unsafe tenant isolation.
- P2: incomplete infrastructure/product foundations, missing tests, broken integrations and current PR work.
- P3: new features, optimization, expansion and non-critical catalog growth.

A new feature must not automatically outrank stabilizing existing work. Before expanding an ecosystem, check the current implementation, open PRs, CI failures and dependency chain.
