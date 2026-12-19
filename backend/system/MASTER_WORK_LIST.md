# SUPREMESETUHUB — Master Work List

**Location:** `backend/system/`  
**Owner:** Repository owner / authorized maintainer  
**Purpose:** Keep a written, continuously reviewable inventory of work so the system can discover, prepare, validate, track, and report repository work without requiring the owner to restate known tasks.

## 1. Operating principle

- Treat this file, the SOP, repository code, open issues, workflow runs, and current branch state as the working record.
- Before acting, inspect the current `main` branch and the relevant files. Never rely only on an old chat summary.
- Reuse existing architecture and naming conventions. Do not create duplicate folders or parallel systems.
- Prefer small, traceable changes. Preserve existing user work.
- Report facts and evidence; never mark work complete merely because files were created.
- If a task is ambiguous, blocked, destructive, security-sensitive, legally sensitive, costs money, or affects production, prepare the work and request owner approval before the consequential action.

## 2. Master work register

Statuses: **DISCOVER** = inspect current state; **READY** = scope and prerequisites documented; **IN PROGRESS** = work started; **BLOCKED** = dependency or approval missing; **VERIFY** = implementation exists but checks remain; **DONE** = evidence-backed acceptance criteria passed.

| ID | Workstream | System must keep ready / check | Completion evidence |
|---|---|---|---|
| SYS-001 | Repository baseline | Default branch, latest commit, working tree context, directory map, naming conventions, duplicate paths | Dated baseline report |
| SYS-002 | Architecture inventory | Backend, core, API, engine, provider, config, storage, database, server, cloud, security, network, monitoring, backup, test and product ecosystems | Canonical path inventory; duplicate/missing-path report |
| SYS-003 | Ecosystem readiness | Each ecosystem's purpose, boundaries, dependencies, owner, interfaces, status and missing components | Ecosystem readiness matrix |
| SYS-004 | Python and PHP parity | Required `manager.py`, `manager.php`, package/init files, consistent metadata and validation boundaries where applicable | Syntax checks and parity report |
| SYS-005 | CI workflows | Workflow inventory, triggers, permissions, concurrency, runner labels, timeouts, caching and artifact retention | Workflow audit and run links |
| SYS-006 | Automated tests | Unit, contract, integration and regression test inventory; identify untested code | Test results with counts and failures |
| SYS-007 | Static quality | Python/PHP syntax, formatting, lint, type checks, JSON/YAML validation and documentation links | Machine-readable check results |
| SYS-008 | Security | Secret scanning, dependency alerts, least privilege, token scopes, input validation, authn/authz and data isolation | Security findings; no secret values in reports |
| SYS-009 | Dependencies and supply chain | Dependency inventory, supported versions, lockfiles, licenses, vulnerabilities and update candidates | Dependency/SBOM and risk report |
| SYS-010 | Configuration | Environment variable catalog, safe examples, configuration validation and environment separation | Config checklist; no real credentials committed |
| SYS-011 | Integrations and providers | Official documentation, API contracts, auth method, scopes, rate limits, sandbox/live status and provider terms | Provider integration matrix |
| SYS-012 | Data and storage | Data ownership, schemas, migrations, retention, backup, restore and tenant isolation | Data lifecycle and restore evidence |
| SYS-013 | Infrastructure | DNS, domains, TLS, CDN, hosting, VPS, servers, VPN, cloud, deployment and infrastructure-as-code readiness | Infrastructure plan and verified health checks |
| SYS-014 | Monitoring and incidents | Health checks, logs, metrics, alerts, incident severity, escalation and recovery runbooks | Monitoring coverage and incident report |
| SYS-015 | Backup and recovery | Backup schedule, encryption, retention, restore drills and recovery objectives | Backup logs and successful restore test |
| SYS-016 | Documentation | README, architecture, API contracts, setup, operations, troubleshooting and change records | Documentation completeness review |
| SYS-017 | Release and deployment | Versioning, changelog, release gates, rollback plan, staging and production approval | Release checklist and deployment evidence |
| SYS-018 | Dashboard and reporting | Dashboard catalog, KPI definitions, data-source status, stale-data warnings and owner-facing summaries | Dated written status report |
| SYS-019 | Legal and policy review | Privacy, data protection, content policy, provider terms, regional legal review and takedown process | Documented review; approval where required |
| SYS-020 | Technical debt and cleanup | Dead code, obsolete workflows, duplicate files, broken references and safe cleanup candidates | Proposed cleanup list; approval before destructive deletion |
| SYS-021 | Cost and capacity | Runner minutes, storage, hosting, API quotas, rate limits and projected costs | Cost/capacity report; no purchases without approval |
| SYS-022 | Owner decisions | Questions, trade-offs, blocked items and actions requiring explicit approval | Decision register with owner and due date |

## 3. Priority order

1. **P0 — Critical:** exposed credentials, active security incident, data loss, broken production service.
2. **P1 — High:** main-branch CI failure, failing critical tests, broken core architecture, backup/restore failure.
3. **P2 — Normal:** missing ecosystem foundations, integration contracts, documentation and quality gaps.
4. **P3 — Improvement:** optimization, refactoring, convenience features and nonessential enhancements.

Do not elevate priority based on guesswork. Record impact, evidence and affected paths.

## 4. Owner-facing written report

Every scheduled or manually triggered review should produce a concise report containing:

- Review date/time (UTC) and exact commit SHA inspected.
- Overall status: READY / IN PROGRESS / BLOCKED / VERIFY / DONE.
- Completed work, with file paths and commit/workflow links.
- Pending work, priority, reason and next safe step.
- Failed or skipped checks, with exact evidence.
- Risks, dependencies, cost implications and required owner decisions.
- Explicit distinction between **implemented**, **tested**, **deployed**, and **live-connected**.

Recommended report location: `backend/system/reports/` (create only when the reporting workflow is implemented).

## 5. Automation boundaries

The system may automatically:
- Inspect repository files, open issues, workflow results and dependency/security alerts available to its permissions.
- Generate inventories, readiness reports and proposed plans.
- Run safe, non-production validation and tests.
- Prepare low-risk documentation or code changes in an isolated reviewable change set, if repository policy permits.
- Notify/report failures and blocked items.

The system must request explicit owner approval before:
- Deleting or moving existing files/branches, force-pushing, rewriting history or changing protected-branch rules.
- Merging high-impact changes, deploying to production, changing DNS/domains, or modifying live infrastructure.
- Creating paid resources, subscriptions or purchases.
- Accessing, printing, exporting or changing secrets, private user data or account permissions.
- Enabling public-facing services or changing legal/content-policy decisions.

Never store passwords, tokens, private keys, recovery codes or secret values in this register, source files, logs or reports.

## 6. What this file does not do by itself

A written register is not an autonomous agent. Actual automatic execution and notifications require configured GitHub Actions/workflows, permitted runners, repository permissions, secure secrets, schedules/events, and (where needed) external integrations. Until those are configured and tested, this file is the specification and checklist—not proof that the system is running automatically.


## 7. SUPREMESETUHUB platform / user-space work register

These work items capture the owner's current product direction. They are **requirements and planned work**, not proof that the features already exist. Initial status is **DISCOVER** unless explicitly marked as an owner decision still required.

| ID | Workstream | Required work / acceptance criteria | Initial status |
|---|---|---|---|
| PLAT-001 | Main foundation and ownership | Document SUPREMESETUHUB as the central platform; separate platform ownership from each user's ownership/administration of their own space | READY |
| PLAT-002 | User identity and Gmail decision | Define account identity, verified email, optional Google OAuth and account recovery; confirm whether Gmail is login-only or a Google storage integration is intended | BLOCKED — owner clarification |
| PLAT-003 | One free space entitlement | Enforce exactly one free space per eligible user, server-side, with duplicate-account abuse controls | READY |
| PLAT-004 | 46 GB free quota | Allocate 46 GB platform-managed quota to the single free space; define units, usage calculation, reserved/system overhead and alerts | READY |
| PLAT-005 | One-year free period | Implement the one-year introductory entitlement, expiry notifications and owner-approved expiry/grace-period policy | BLOCKED — expiry behavior decision |
| PLAT-006 | Paid plans | Support monthly and yearly plans; lifetime plan is out of scope unless owner later approves a defined offer | READY |
| PLAT-007 | Bharat and global payments | Evaluate gateways, currencies, taxes, payment methods, refunds, chargebacks and regional availability | DISCOVER |
| PLAT-008 | Automated billing | Implement checkout, signed/idempotent webhooks, invoices, renewals, failed-payment handling and reconciliation | DISCOVER |
| PLAT-009 | Additional spaces | Allow second and subsequent spaces only through paid purchase; automate provisioning, billing and entitlement checks | READY |
| PLAT-010 | Storage add-ons | Allow purchase of additional capacity; meter usage and enforce quota automatically | READY |
| PLAT-011 | Storage marketplace / reseller | Design capacity-backed storage resale, allocation, pricing, commission ledger, refunds and audit trail | DISCOVER |
| PLAT-012 | Space transfer / resale | Implement verified seller/buyer consent, ownership change, payment settlement, data handover and immutable audit records | DISCOVER |
| PLAT-013 | Independent user dashboard | Provide per-space login/dashboard for billing, storage, team, customers, reports and settings | READY |
| PLAT-014 | Teams and permissions | Implement role-based access for cofounders, admins, managers and employees with least privilege | DISCOVER |
| PLAT-015 | White-label and custom domains | Support branding, logo, colors, domain verification, TLS and tenant routing | DISCOVER |
| PLAT-016 | Website/software/app tools | Define self-build capabilities and platform-assisted builders; document supported technology boundaries | DISCOVER |
| PLAT-017 | Product/service selling | Support user catalog, orders, payments, customer records and service delivery workflows | DISCOVER |
| PLAT-018 | Referral / affiliate / direct selling | Build transparent transaction-based attribution, commission calculation, payout, refund reversal and compliance checks; no recruitment-only rewards | DISCOVER |
| PLAT-019 | Backup, export and restore | Provide user-initiated export, automated backups, retention controls and tested restore procedures | READY |
| PLAT-020 | Tenant isolation and privacy | Enforce tenant-scoped authorization, data isolation, encryption, audit logs, retention and deletion controls | DISCOVER |
| PLAT-021 | Capacity and cost model | Validate actual storage capacity, redundancy, backup overhead, compute, bandwidth, runner/API costs and margins before selling quotas | DISCOVER |
| PLAT-022 | Observability and reporting | Report space provisioning, storage usage, payment state, failed jobs, quota events and service health | DISCOVER |
| PLAT-023 | Test and launch readiness | Add unit/integration/security/billing/quota/tenancy/restore tests; staging evidence and release gates before production | DISCOVER |

### 7.1 Confirmed product decisions
- One free space per eligible user; no second free space.
- The single free space has a 46 GB platform-managed quota.
- The free introductory term is one year, not lifetime.
- Monthly and yearly paid plans are intended; lifetime is not currently planned.
- Bharat and Global World payments are intended.
- Additional spaces and additional storage are paid.
- User-owned spaces may support independent teams, branding, business activity, data export and backup.
- Space transfer/resale and storage resale are intended but require safe implementation and policy controls.

### 7.2 Open owner decisions
1. Is Gmail only the user's sign-in/email identity, or is a Google Drive/Gmail storage integration intended? The platform's 46 GB quota must not be represented as extra Gmail mailbox quota.
2. What should happen when the one-year free term expires: grace period, read-only access, paid upgrade, export window or another policy?
3. What are the plan prices, supported currencies, payment gateways and refund rules?
4. What are the transfer/resale eligibility rules and commission percentages?
5. What are the storage unit convention (GB vs GiB), retention period, backup frequency and recovery targets?

### 7.3 Work status reporting rule
For every PLAT item, report separately: **DESIGNED**, **IMPLEMENTED**, **TESTED**, **DEPLOYED**, and **LIVE-CONNECTED**. Do not use a single “complete” label where only documentation or code exists. Each status requires a commit, test result, configuration evidence or live integration evidence as appropriate.


## 8. Complete repository scope and current execution queue

The Master Work List is the execution tracker for the complete catalog in `backend/system/SYSTEM_WORK_CATALOG.md`. It covers existing, active, unfinished and future work across the entire repository—not only user-space/storage requirements.

### 8.1 Canonical work domains
Use the IDs and acceptance criteria in the catalog for:
- Repository governance, architecture, task discovery, planning, SOP and owner reports.
- Backend foundation, API, CORE, ENGINE, DATABASE, STORAGE, Python/PHP and layer-boundary validation.
- Servers, operating systems, VPS, hosting, cloud, containers, network, WiFi, VPN, DNS, domains and CDN.
- Software, CodeSetuHub, WebPress, WebSetuHub, GlobalSetuHub, websites, web apps, Android/iOS and desktop apps.
- Identity, Gmail/Google OAuth decision, email, communication, security, permissions, privacy and provider integrations.
- AI, automation, MCP, CI/CD, runners, tests, monitoring, backup/recovery, analytics and support.
- User spaces, one free space, 46 GB quota, subscriptions, payments, additional spaces/storage, transfer/resale, dashboards and commerce.
- Global human, community, health, education, business, government, agriculture, culture, research and other sector ecosystems.
- Legal, compliance, IP, finance, customer lifecycle, pricing and service operations.

### 8.2 Current repository snapshot — refresh on every run
The following items were visible in the GitHub inspection used to create the catalog. These are not permanent statuses; re-fetch before acting.

**Open PRs observed:**
- #964 Adobe API canonical families and CI strengthening.
- #959 Workflow pause control / Adobe Core priority.
- #955 Google CI canonical entry points.
- #952 VPN, VPS, MCP and FTP backend ecosystems.
- #846/#845 entity-relationship API architecture and global workflow mirrors.
- #840/#839/#838/#837 Google official inventory and API product inventory batches.
- #760/#757/#738/#737/#736/#735/#734/#733/#732 Google CORE, workflow, catalog and official-source work.
- #670/#669/#637/#601 entity relationships, component managers and Google/GitHub API inventory.
- #582/#559/#558 data-protection and healthcare/government ecosystem work.
- #429 main-to-backup/main synchronization.
- Older recovery, server-refactor and ecosystem-alignment PRs also exist and require a dependency/overlap review.

**Workflow results observed:**
- Adobe Ecosystem Master CI for commit `4f08f9f`: success.
- Google Storage, Google Cloud, Google Master, Google Engine and Google Server workflows for commit `4f08f9f`: failure.
- CodeQL dynamic scans for the newest system-document commits: in progress at inspection time; earlier recent scans included failures.
- Recheck live run/job status and logs before assigning root cause or closing any item.

### 8.3 Immediate execution queue
1. Fetch current GitHub Actions runs and inspect exact failed Google jobs/logs; classify root causes.
2. Recheck CodeQL latest runs and remediate verified findings.
3. Review PR #964 checks, diff and current state; do not treat an open PR as merged.
4. Review #959, #955 and #952 for scope, dependencies, conflicts and checks.
5. Audit all open PRs for duplicate/stale/recovery/dependent work; no mass merge or closure.
6. Reconcile Google and Adobe ecosystem folder, catalog, workflow and test standards.
7. Verify API/CORE/ENGINE/DATABASE/STORAGE boundaries and add automated architecture tests.
8. Audit the four product foundations (CodeSetuHub, WebPress, WebSetuHub, GlobalSetuHub) for actual code, API, tests and deployment readiness.
9. Build a complete directory/ecosystem inventory in manageable batches; GitHub recursive tree responses can be truncated.
10. Map every catalog work ID to canonical source paths, related PRs/issues, tests and owner decisions.

### 8.4 Work status columns required
For each work ID maintain:
- **DOCUMENTED** — requirement and scope recorded.
- **IMPLEMENTED** — code/configuration exists in canonical paths.
- **TESTED** — required checks passed with evidence.
- **DEPLOYED** — release/deployment evidence exists.
- **LIVE-CONNECTED** — authorized live end-to-end verification succeeded.

A single DONE label is allowed only when all stages applicable to that item are satisfied. For a planning-only item, explicitly mark deployment/live connection as not applicable rather than implying completion.


## 7. Daily operating and intelligence work

The following workstreams are recurring daily requirements. Their status must be refreshed from actual workflow runs and evidence; documentation alone does not mean automation is active.

| ID | Workstream | Daily requirement | Evidence / owner output |
|---|---|---|---|
| INT-001 | Main-branch and five-layer health | Inspect latest main SHA; check CORE, API, ENGINE, DATABASE, STORAGE, tests, PRs, Actions and security alerts. | Dated SHA-based health report and exact run/check links. |
| INT-002 | Infrastructure health | Check server, VPS, hosting, OS, cloud, containers and deployment configuration; run live probes only when authorized and configured. | PASS/FAIL/WARNING/BLOCKED/NOT CONFIGURED matrix. |
| INT-003 | Network and web-property health | Check network, WiFi, VPN, DNS, CDN, domains, TLS, websites, web apps and CMS. Never expose credentials or secrets. | Safe configuration/probe evidence and failures. |
| INT-004 | Bharat intelligence | Research current developments relevant to people, technology, economy, jobs, skills, business, infrastructure and regulation. | Dated source-backed Bharat brief. |
| INT-005 | Global intelligence | Research international developments and provider/market shifts relevant to SUPREMESETUHUB. | Dated source-backed global brief. |
| INT-006 | Future foresight | Track 3/12/36-month scenarios, drivers, uncertainty, early signals and forecast accuracy. | Confidence-rated outlook; facts separate from forecasts. |
| INT-007 | People-problem research | Identify recurring problems across personal, family, education, work, jobs, business and organizational segments using ethical evidence. | Problem register with sources, sample limits and severity. |
| INT-008 | Solution-gap and uniqueness research | Compare existing alternatives; identify verified unmet needs and potential differentiated solutions. | Competitor/alternative map and solution hypotheses; no unsupported uniqueness claims. |
| INT-009 | Validation and prioritization | Recommend low-cost user validation, metrics, failure thresholds, feasibility, cost, risk and next step. | DISCOVER MORE / VALIDATE / PROTOTYPE / DEFER / REJECT decision. |
| INT-010 | Daily consolidated owner report | Combine technical status, Bharat/global intelligence, foresight, people problems, opportunities and owner decisions. | Dated report with links; preserve report history. |
| INT-011 | Schedule and delivery proof | Configure daily schedule (target 06:00 IST / 00:30 UTC) after workflow review; verify successful run and approved report delivery. | Workflow run ID, logs, report link and notification evidence. |

### Daily report classification
Every finding must be labelled **VERIFIED FACT**, **ANALYSIS**, **HYPOTHESIS** or **FORECAST**. Include source URL, publisher, publication date and access date. Record confidence and limitations. Use public or explicitly authorized sources; do not collect private personal data. Do not claim a live system is healthy unless an authorized live check actually ran. Do not merge, deploy, change secrets/permissions, modify live infrastructure, spend money or contact people automatically; obtain owner approval first.

### Initial implementation queue
1. Audit existing Actions workflows for daily schedule overlap, runner capacity, concurrency and least-privilege permissions.
2. Design the daily read-only inspection workflow and modular check jobs for five backend layers, infrastructure, network and web properties.
3. Add approved external-source research process for Bharat/global intelligence and source provenance.
4. Add people-problem evidence register, existing-alternative comparison and validation template.
5. Add dated daily report generation and retention; select/approve owner notification destination.
6. Run a dry-run, validate output and permissions, then enable the daily schedule after review.
7. Monitor actual scheduled runs and report failures; do not mark this system operational until evidence confirms successful execution and delivery.
