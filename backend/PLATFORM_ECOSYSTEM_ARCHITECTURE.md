# SUPREMESETUHUB — Four Independent Platform Ecosystems

| Platform | Canonical path | Responsibility | Reference model |
|---|---|---|---|
| CodeSetuHub | `backend/codesetuhub/global_ecosystem/global_codesetuhub_ecosystem/` | Code hosting, source control, developer collaboration and delivery | GitHub-like, independently implemented |
| WebPress | `backend/webpress/global_ecosystem/global_webpress_ecosystem/` | CMS, site builder, content and publishing | WordPress-like, independently implemented |
| WebSetuHub | `backend/websetuhub/global_ecosystem/global_websetuhub_ecosystem/` | Domains, DNS, hosting, deployment and website infrastructure | Integrated control plane |
| GlobalSetuHub | `backend/globalsetuhub/global_ecosystem/global_setuhub_ecosystem/` | Work, business, services and opportunities across Bharat and global markets | Integrated work/business platform |

## Separation and ownership
- CodeSetuHub owns its developer-platform product data and workflows. GitHub is only a possible external provider/reference.
- WebPress owns its CMS and publishing product. Existing `backend/wordpress/` remains separate; it is not renamed or overwritten.
- WebSetuHub owns customer-facing domain/hosting orchestration. Existing domain, DNS, hosting, cloud, server, storage and website services remain canonical shared infrastructure.
- GlobalSetuHub owns the work/business product experience and cross-domain orchestration. Existing business, CRM, projects, opportunities, organizations, teams and payment packages remain canonical domain services.

## Shared rules
1. Separate product identity, data ownership, APIs, permissions, UX and release lifecycle.
2. Integrate using versioned contracts; do not duplicate shared service source-of-truth data.
3. Design tenant isolation, RBAC, audit, encryption, backup/recovery, export/deletion, localization and jurisdiction controls from the start.
4. Third-party names are capability references only; do not copy protected code, branding or proprietary assets.
5. All four manifests currently state `ARCHITECTURE_FOUNDATION`, `runtime_status=NOT_DEPLOYED`, `api_status=NOT_IMPLEMENTED` and `production_ready=false`.

## Next gates
Approve domain models, user roles, tenant boundaries and API contracts; build identity/security/persistence; implement one vertical slice per platform; add CI and deployment gates; verify monitoring, backup/recovery and security before production claims.
