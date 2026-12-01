# GITHUB API ECOSYSTEM

Canonical provider-owned catalog for GitHub's official REST and GraphQL APIs. The provider folder follows the same root naming convention as Google, AWS, Apple, Adobe, DeepSeek and DigitalOcean.

## Canonical entry points

- `manager.py`: root `GitHubApiEcosystemManager` with family discovery and status metadata.
- `manager.php`: PHP metadata facade.
- `github_api_ecosystem.py`: provider-level metadata.
- `official_api_catalog.py`: canonical 12-surface API catalogue plus 29 REST resource groups.
- `OFFICIAL_API_INVENTORY.md`: human-readable official API inventory and source map.
- `tests/`: catalogue and inventory contract tests.

## API family structure

- `github_rest_api_ecosystem/` — REST API: REST resources, pagination, rate limits and endpoint-specific operations.
- `github_graphql_api_ecosystem/` — GraphQL API: queries, mutations, schemas and API versioning.
- `github_repositories_api_ecosystem/` — Repositories API: repositories, branches, commits, trees, blobs, contents and releases.
- `github_issues_api_ecosystem/` — Issues API: issues, labels, milestones, assignees and issue comments.
- `github_pull_requests_api_ecosystem/` — Pull Requests API: pull requests, reviews, review comments, review requests and merge operations.
- `github_actions_api_ecosystem/` — Actions API: workflows, workflow runs, jobs, logs, artifacts and workflow permissions.
- `github_apps_api_ecosystem/` — Apps API: GitHub Apps, installations, app permissions and installation access tokens.
- `github_authentication_api_ecosystem/` — Authentication API: fine-grained personal access tokens, OAuth flows, GitHub App authentication and token handling.
- `github_webhooks_api_ecosystem/` — Webhooks API: webhook subscriptions, deliveries, signatures, event processing and retries.
- `github_checks_api_ecosystem/` — Checks API: check runs, check suites and commit status reporting.
- `github_security_api_ecosystem/` — Security API: code scanning, secret scanning, Dependabot alerts and security advisories.
- `github_organizations_api_ecosystem/` — Organizations API: organizations, teams, members, roles and organization-level controls.

Every API family folder contains `manager.py`, `manager.php`, `README.md` and `__init__.py`. These managers provide discovery metadata only; they do not perform API calls.

## REST resource group catalogue

The 12 top-level discovery families are retained. The REST family additionally exposes 29 official REST resource categories through `list_rest_resource_groups()` and the root manager's `list_rest_resources()` method. These are categories under REST, not duplicate top-level API ecosystems.

## Official source-of-truth inventory

See [OFFICIAL_API_INVENTORY.md](OFFICIAL_API_INVENTORY.md) for the complete 12-surface and 29-resource-group source map.

GitHub publishes REST API descriptions in OpenAPI 3.0 and 3.1 formats and a separate GraphQL schema/reference:

- REST OpenAPI description: https://docs.github.com/en/rest/about-the-rest-api/about-the-openapi-description-for-the-rest-api
- REST specification repository: https://github.com/github/rest-api-description
- GraphQL schema reference: https://docs.github.com/en/graphql/reference
- Webhooks: https://docs.github.com/en/webhooks

## Shared category mappings

- `backend/api/global_ecosystem/global_api_ecosystem/global_developer_api_ecosystem/github_developer_api_ecosystem/`
- `backend/api/global_ecosystem/global_api_ecosystem/global_software_api_ecosystem/github_software_api_ecosystem/`
- `backend/api/global_ecosystem/global_api_ecosystem/global_tools_api_ecosystem/github_tools_api_ecosystem/`

## Existing implementation boundary

`backend/api/connectors.py` and the shared integration provider implement only the documented subset of authenticated GitHub operations. This catalogue and its family folders are not proof of complete endpoint adapters, account entitlements or a live connection.

## Integration and security requirements

- Use GitHub's official API documentation as the source of truth for endpoints, permissions, scopes and API versions.
- Keep tokens and app private keys in environment variables or a managed secret store; never commit secrets.
- Apply least-privilege permissions and repository/organization scoping.
- Handle pagination, rate limits, secondary rate limits, retries and webhook signature verification.
- Add endpoint-specific tests before enabling write operations.

Live connection verified: **No**.

## Backend API connection

The backend includes an authenticated GitHub REST provider registered as `GITHUB`. Runtime secret configuration and read-only routes are documented in the integration provider documentation. Current API coverage is partial; repository writes, pull requests, Actions, webhooks, GraphQL and security operations require separate endpoint implementations, least-privilege permissions and tests.
