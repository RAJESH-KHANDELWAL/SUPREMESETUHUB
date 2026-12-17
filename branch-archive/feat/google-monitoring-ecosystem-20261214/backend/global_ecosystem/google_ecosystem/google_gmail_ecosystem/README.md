# Google Gmail Ecosystem

## Product scope

Email service; Gmail clients, mailbox features, Workspace integration, Gmail API, authentication/authorization, quotas, compliance and documented admin controls.

## Technical layer applicability

| Layer | Status | Scope |
|---|---|---|
| CORE | applicable | Product identity, features, lifecycle and user/admin contracts |
| API | applicable | Official API resources, methods, OAuth scopes, quotas, SDKs and versions |
| ENGINE | unknown | Public processing behavior only; private internals are not assumed |
| SERVER | unknown | Public endpoints and service-delivery contracts only |
| STORAGE | applicable | Product-owned mail/file content, documented storage and retention controls |
| DATABASE | unknown | Do not assume internal database implementation; document exposed data models only |
| CLOUD | unknown | Map Google Cloud only where a documented integration/dependency exists |

## Official sources
- Product: https://www.google.com/gmail/about/
- Developer documentation: https://developers.google.com/gmail/api

## Evidence rules
- Cite Google-owned documentation for concrete product/API claims.
- Mark undocumented implementation details as `unknown`.
- Gmail mailbox data and Drive file data are separate product domains.
- Separate Workspace plan features from consumer-account features.
- No live account, mailbox, file, credential or infrastructure access is configured.
