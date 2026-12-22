# GitHub Official Product and Feature Inventory

Reviewed 2026-12-01 against GitHub-owned product, pricing, feature and documentation pages.

## Official products and platform services

| CORE package | Official name | Classification | Official source |
|---|---|---|---|
| `github_copilot_core_ecosystem/` | GitHub Copilot | product | https://docs.github.com/en/copilot |
| `github_actions_core_ecosystem/` | GitHub Actions | product | https://docs.github.com/en/actions |
| `github_codespaces_core_ecosystem/` | GitHub Codespaces | product | https://docs.github.com/en/codespaces |
| `github_packages_core_ecosystem/` | GitHub Packages | product | https://docs.github.com/en/packages |
| `github_pages_core_ecosystem/` | GitHub Pages | product | https://docs.github.com/en/pages |
| `github_advanced_security_core_ecosystem/` | GitHub Advanced Security | product family | https://docs.github.com/en/get-started/learning-about-github/about-github-advanced-security |
| `github_code_security_core_ecosystem/` | GitHub Code Security | product | https://docs.github.com/en/code-security |
| `github_secret_protection_core_ecosystem/` | GitHub Secret Protection | product | https://docs.github.com/en/code-security/secret-scanning |
| `github_code_quality_core_ecosystem/` | GitHub Code Quality | product | https://docs.github.com/en/code-quality |
| `github_enterprise_cloud_core_ecosystem/` | GitHub Enterprise Cloud | enterprise platform | https://docs.github.com/en/enterprise-cloud |
| `github_enterprise_server_core_ecosystem/` | GitHub Enterprise Server | enterprise platform | https://docs.github.com/en/enterprise-server |
| `github_issues_core_ecosystem/` | GitHub Issues | platform feature | https://docs.github.com/en/issues |
| `github_projects_core_ecosystem/` | GitHub Projects | platform feature | https://docs.github.com/en/issues/planning-and-tracking-with-projects |
| `github_discussions_core_ecosystem/` | GitHub Discussions | platform feature | https://docs.github.com/en/discussions |
| `github_apps_core_ecosystem/` | GitHub Apps | developer platform | https://docs.github.com/en/apps |
| `github_models_core_ecosystem/` | GitHub Models | product | https://docs.github.com/en/github-models |
| `github_desktop_core_ecosystem/` | GitHub Desktop | client app | https://docs.github.com/en/desktop |
| `github_cli_core_ecosystem/` | GitHub CLI | client app | https://cli.github.com/manual/ |
| `github_mobile_core_ecosystem/` | GitHub Mobile | client app | https://docs.github.com/en/get-started/using-github/github-mobile |
| `github_sponsors_core_ecosystem/` | GitHub Sponsors | community program | https://docs.github.com/en/sponsors |
| `github_education_core_ecosystem/` | GitHub Education | education program | https://education.github.com/ |
| `github_spark_core_ecosystem/` | GitHub Spark | product | https://github.com/features/spark |
| `github_mcp_registry_core_ecosystem/` | GitHub MCP Registry | platform service (public preview) | https://docs.github.com/en/copilot/concepts/customizations/mcp |
| `github_sandbox_core_ecosystem/` | GitHub Copilot Cloud Sandboxes | Copilot platform service | https://docs.github.com/en/copilot/concepts/security-governance-and-network-settings/about-cloud-sandboxes |
| `github_git_lfs_core_ecosystem/` | Git Large File Storage | product feature | https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-git-large-file-storage |
| `github_marketplace_core_ecosystem/` | GitHub Marketplace | platform service | https://github.com/marketplace |

## Official feature groups

GitHub's public Features page groups capabilities into **Plan, Code, Review, Secure and Ship**. Features are recorded under their owning product family rather than incorrectly treated as standalone products.

- **Plan:** Issues, Projects, Charts and insights, Repository insights.
- **Code:** GitHub Copilot, Copilot CLI, Repositories, APIs, GitHub CLI, GitHub Desktop.
- **Review:** Pull requests, Stacked pull requests, Copilot code review, Protected branches.
- **Secure:** Dependabot, Copilot Autofix, Code scanning, Secret scanning, Security campaigns, Repository rules.
- **Ship:** GitHub Actions, Webhooks, GitHub-hosted runners, Self-hosted runners, Workflow templates, GitHub Marketplace.

Official feature source: https://github.com/features  
Official pricing and add-ons: https://github.com/pricing

## Classification and boundaries

Product, feature, client application, enterprise plan, community program and public-preview service are intentionally distinguished. Catalogue entries do not imply plan entitlement, account enablement, runtime integration or complete API coverage. GitHub MCP Registry is public preview. Cloud sandboxes are GitHub-managed environments for Copilot sessions, not customer-managed compute.

Machine-readable source: `official_product_catalog.py`. New product packages expose metadata-only Python/PHP managers and service facades.
