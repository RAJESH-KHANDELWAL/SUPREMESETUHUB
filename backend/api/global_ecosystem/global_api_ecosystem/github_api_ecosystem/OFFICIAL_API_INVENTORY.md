# GITHUB OFFICIAL API INVENTORY

**Source snapshot:** 2026-12-01  
**Scope:** documented GitHub API surfaces and REST resource categories. This inventory is a navigational catalogue, not a claim that every endpoint is implemented or enabled for a particular account.

## Official source of truth

- REST API overview: https://docs.github.com/en/rest
- REST OpenAPI description: https://docs.github.com/en/rest/about-the-rest-api/about-the-openapi-description-for-the-rest-api
- Official REST OpenAPI specification repository: https://github.com/github/rest-api-description
- GraphQL API reference/schema: https://docs.github.com/en/graphql/reference
- Webhooks documentation: https://docs.github.com/en/webhooks
- Authentication documentation: https://docs.github.com/en/rest/authentication

GitHub publishes the REST description in OpenAPI formats and maintains a separate GraphQL schema/reference. Webhooks are documented as event-delivery contracts. The catalogue below keeps those surfaces distinct from REST resource categories.

## Documented API surfaces (12 catalogue entries)

| Slug | Surface | Official reference | Classification |
|---|---|---|---|
| `rest` | GitHub REST API | https://docs.github.com/en/rest | REST HTTP API; OpenAPI description |
| `graphql` | GitHub GraphQL API | https://docs.github.com/en/graphql | GraphQL API and schema |
| `webhooks` | GitHub Webhooks | https://docs.github.com/en/webhooks | Event delivery and payload contracts |
| `authentication` | API authentication | https://docs.github.com/en/rest/authentication | Authentication and authorization guidance |
| `apps` | GitHub Apps | https://docs.github.com/en/apps | App lifecycle and installation integration |
| `repositories` | Repositories | https://docs.github.com/en/rest/repos | REST resource family |
| `issues` | Issues | https://docs.github.com/en/rest/issues | REST resource family |
| `pull_requests` | Pull requests | https://docs.github.com/en/rest/pulls | REST resource family |
| `actions` | Actions | https://docs.github.com/en/rest/actions | REST resource family |
| `checks` | Checks | https://docs.github.com/en/rest/checks | REST resource family |
| `security` | Security | https://docs.github.com/en/rest/code-scanning | REST resource family |
| `organizations` | Organizations and teams | https://docs.github.com/en/rest/orgs | REST resource family |

The 12 entries are the repository's provider-level discovery families. Some are conceptual REST groupings or integration guidance and are not 12 independent wire protocols.

## REST resource groups (29 catalogue entries)

These are resource categories under the REST API, not 29 additional top-level API ecosystems or provider roots.

| Slug | Resource group | Official reference |
|---|---|---|
| `activity` | Activity | https://docs.github.com/en/rest/activity |
| `billing` | Billing | https://docs.github.com/en/rest/billing |
| `code_scanning` | Code scanning | https://docs.github.com/en/rest/code-scanning |
| `code_security` | Code security | https://docs.github.com/en/rest/code-security |
| `codespaces` | Codespaces | https://docs.github.com/en/rest/codespaces |
| `copilot` | Copilot | https://docs.github.com/en/rest/copilot |
| `dependabot` | Dependabot | https://docs.github.com/en/rest/dependabot |
| `dependency_graph` | Dependency graph | https://docs.github.com/en/rest/dependency-graph |
| `enterprise_admin` | Enterprise administration | https://docs.github.com/en/rest/enterprise-admin |
| `gists` | Gists | https://docs.github.com/en/rest/gists |
| `git` | Git database | https://docs.github.com/en/rest/git |
| `gitignore` | Gitignore | https://docs.github.com/en/rest/gitignore |
| `interactions` | Interactions | https://docs.github.com/en/rest/interactions |
| `licenses` | Licenses | https://docs.github.com/en/rest/licenses |
| `markdown` | Markdown | https://docs.github.com/en/rest/markdown |
| `meta` | Meta | https://docs.github.com/en/rest/meta |
| `migrations` | Migrations | https://docs.github.com/en/rest/migrations |
| `packages` | Packages | https://docs.github.com/en/rest/packages |
| `projects` | Projects | https://docs.github.com/en/rest/projects |
| `rate_limit` | Rate limit | https://docs.github.com/en/rest/rate-limit |
| `reactions` | Reactions | https://docs.github.com/en/rest/reactions |
| `search` | Search | https://docs.github.com/en/rest/search |
| `secret_scanning` | Secret scanning | https://docs.github.com/en/rest/secret-scanning |
| `security_advisories` | Security advisories | https://docs.github.com/en/rest/security-advisories |
| `teams` | Teams | https://docs.github.com/en/rest/teams |
| `users` | Users | https://docs.github.com/en/rest/users |
| `deployments` | Deployments | https://docs.github.com/en/rest/deployments |
| `pages` | Pages | https://docs.github.com/en/rest/pages |
| `releases` | Releases | https://docs.github.com/en/rest/repos |

The category list is a curated grouping of the official REST reference. The published OpenAPI description remains authoritative for current endpoint paths, methods, parameters, schemas and deprecations.

## Versioning, permissions and implementation status

- GitHub REST requests should use the documented REST API versioning and media-type requirements.
- Authentication and fine-grained permissions are endpoint-specific; consult each endpoint's permission table.
- Handle pagination, primary and secondary rate limits, conditional requests and retry guidance.
- Verify webhook signatures and delivery handling before accepting events.
- Do not infer plan entitlement or organization access from catalogue presence.
- Existing backend integration coverage is partial. This catalogue does not implement all listed endpoints.

**Live connection verified:** No.  
**Requests enabled by this catalogue:** No.  
**Inventory status:** official-documentation-linked; not runtime-verified.
