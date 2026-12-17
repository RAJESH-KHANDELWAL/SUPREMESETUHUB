# GitHub Official API Inventory

Reviewed 2026-12-01 against GitHub-owned API documentation and the official REST OpenAPI description.

## Canonical API surfaces

| API family folder | Official API surface | Reference |
|---|---|---|
| `github_rest_api_ecosystem/` | REST API | https://docs.github.com/en/rest |
| `github_graphql_api_ecosystem/` | GraphQL API | https://docs.github.com/en/graphql |
| `github_webhooks_api_ecosystem/` | Webhooks and event payloads | https://docs.github.com/en/webhooks |
| `github_authentication_api_ecosystem/` | Authentication and permissions | https://docs.github.com/en/rest/authentication |
| `github_apps_api_ecosystem/` | GitHub Apps and installations | https://docs.github.com/en/apps |
| `github_repositories_api_ecosystem/` | Repository endpoints | https://docs.github.com/en/rest/repos |
| `github_issues_api_ecosystem/` | Issues endpoints | https://docs.github.com/en/rest/issues |
| `github_pull_requests_api_ecosystem/` | Pull request endpoints | https://docs.github.com/en/rest/pulls |
| `github_actions_api_ecosystem/` | Actions endpoints | https://docs.github.com/en/rest/actions |
| `github_checks_api_ecosystem/` | Checks endpoints | https://docs.github.com/en/rest/checks |
| `github_security_api_ecosystem/` | Security endpoints | https://docs.github.com/en/rest/code-scanning |
| `github_organizations_api_ecosystem/` | Organizations and teams | https://docs.github.com/en/rest/orgs |

## REST API resource groups

These are endpoint/resource categories within the canonical REST API family, not additional independent API products or duplicate top-level families. They are discoverable from `official_api_catalog.py` through `list_rest_resource_groups()`.

- **Activity** — https://docs.github.com/en/rest/activity
- **Billing** — https://docs.github.com/en/rest/billing
- **Code scanning** — https://docs.github.com/en/rest/code-scanning
- **Code security** — https://docs.github.com/en/rest/code-security
- **Codespaces** — https://docs.github.com/en/rest/codespaces
- **Copilot** — https://docs.github.com/en/rest/copilot
- **Dependabot** — https://docs.github.com/en/rest/dependabot
- **Dependency graph** — https://docs.github.com/en/rest/dependency-graph
- **Enterprise administration** — https://docs.github.com/en/rest/enterprise-admin
- **Gists** — https://docs.github.com/en/rest/gists
- **Git database** — https://docs.github.com/en/rest/git
- **Gitignore** — https://docs.github.com/en/rest/gitignore
- **Interactions** — https://docs.github.com/en/rest/interactions
- **Licenses** — https://docs.github.com/en/rest/licenses
- **Markdown** — https://docs.github.com/en/rest/markdown
- **Meta** — https://docs.github.com/en/rest/meta
- **Migrations** — https://docs.github.com/en/rest/migrations
- **Packages** — https://docs.github.com/en/rest/packages
- **Projects** — https://docs.github.com/en/rest/projects
- **Rate limit** — https://docs.github.com/en/rest/rate-limit
- **Reactions** — https://docs.github.com/en/rest/reactions
- **Search** — https://docs.github.com/en/rest/search
- **Secret scanning** — https://docs.github.com/en/rest/secret-scanning
- **Security advisories** — https://docs.github.com/en/rest/security-advisories
- **Teams** — https://docs.github.com/en/rest/teams
- **Users** — https://docs.github.com/en/rest/users
- **Deployments** — https://docs.github.com/en/rest/deployments
- **Pages** — https://docs.github.com/en/rest/pages
- **Releases** — https://docs.github.com/en/rest/repos

## Official source of truth

GitHub states that its REST API is fully described by a public OpenAPI-compliant description, available in OpenAPI 3.0 and 3.1, and used to generate the REST API reference. Source repository: https://github.com/github/rest-api-description

The GraphQL reference is generated from GitHub's GraphQL schema: https://docs.github.com/en/graphql/reference  
Webhooks and event payload documentation: https://docs.github.com/en/webhooks

## Architecture and status

The 12 canonical API family folders retain their existing package structure and manager/service boundaries. REST resource groups are catalogued under the REST API family to avoid creating duplicate top-level API ecosystems.

These packages are catalogue/manager scaffolds. They do not imply complete endpoint adapters, credentials, account entitlements or a live connection. Authentication, endpoint execution, pagination, rate-limit handling, webhook delivery and persistence remain in their designated integration/API/engine layers.
