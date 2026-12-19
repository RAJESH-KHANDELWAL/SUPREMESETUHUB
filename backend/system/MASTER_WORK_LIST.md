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
