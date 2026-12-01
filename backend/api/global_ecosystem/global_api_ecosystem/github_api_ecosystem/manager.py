"""Canonical GitHub API manager: official surfaces, REST groups and domain discovery."""
from .github_api_ecosystem import GITHUB_API_ECOSYSTEM
from .official_api_catalog import (
    list_official_api_surfaces, get_official_api_surface,
    list_rest_resource_groups, get_rest_resource_group,
)

_API_DOMAIN_MAP = {
    "rest": "REST_API", "graphql": "GRAPHQL_API", "webhooks": "WEBHOOKS",
    "authentication": "AUTHENTICATION_AND_AUTHORIZATION", "apps": "GITHUB_APPS",
    "repositories": "REPOSITORIES", "issues": "ISSUES_AND_PROJECTS",
    "pull_requests": "PULL_REQUESTS_AND_REVIEWS", "actions": "ACTIONS_AND_AUTOMATION",
    "checks": "CHECKS_AND_STATUS", "security": "SECURITY",
    "organizations": "ORGANIZATIONS_AND_ENTERPRISE",
}
_API_DOMAIN_PURPOSE = {
    "REST_API": "Resource-oriented REST endpoints documented by GitHub.",
    "GRAPHQL_API": "Schema-driven GitHub GraphQL API.",
    "WEBHOOKS": "Event delivery and webhook payload contracts.",
    "AUTHENTICATION_AND_AUTHORIZATION": "Tokens, OAuth, GitHub App authentication and permissions.",
    "GITHUB_APPS": "App registration, installation, permissions and app lifecycle APIs.",
    "REPOSITORIES": "Repository, git data, branches, contents and metadata resources.",
    "ISSUES_AND_PROJECTS": "Issues, discussions, milestones, labels and project resources.",
    "PULL_REQUESTS_AND_REVIEWS": "Pull requests, reviews, review comments and merge resources.",
    "ACTIONS_AND_AUTOMATION": "Workflow, run, artifact and Actions management endpoints.",
    "CHECKS_AND_STATUS": "Check runs, check suites and commit status resources.",
    "SECURITY": "Code scanning, secret scanning, Dependabot and security advisory resources.",
    "ORGANIZATIONS_AND_ENTERPRISE": "Organization, team, enterprise and administration resources.",
}

class GitHubApiEcosystemManager:
    def status(self):
        return {"provider": "github", "ecosystem": "GITHUB API ECOSYSTEM",
                "family_count": len(list_official_api_surfaces()),
                "rest_resource_group_count": len(list_rest_resource_groups()),
                "api_domain_count": len(_API_DOMAIN_PURPOSE),
                "live_connection_verified": False, "requests_enabled": False}
    def list_families(self): return list_official_api_surfaces()
    def get_family(self, slug): return get_official_api_surface(slug)
    def list_rest_resources(self): return list_rest_resource_groups()
    def get_rest_resource(self, slug): return get_rest_resource_group(slug)
    def official_api_summary(self):
        surfaces = list_official_api_surfaces()
        resources = list_rest_resource_groups()
        return {"provider": "github", "official_api_surface_count": len(surfaces),
                "rest_resource_group_count": len(resources),
                "api_domain_count": len(_API_DOMAIN_PURPOSE),
                "official_sources": {
                    "rest_openapi": "https://github.com/github/rest-api-description",
                    "rest_docs": "https://docs.github.com/en/rest",
                    "graphql_schema_reference": "https://docs.github.com/en/graphql/reference",
                    "webhooks": "https://docs.github.com/en/webhooks",
                },
                "runtime_verified": False,
                "note": "Documentation inventory only; it does not assert complete endpoint adapters, credentials or live API execution."}
    def list_domains(self):
        surfaces = list_official_api_surfaces()
        return {"success": True, "domain_count": len(_API_DOMAIN_PURPOSE),
                "domains": [{"domain_id": domain, "purpose": purpose,
                             "surface_count": sum(1 for x in surfaces if _API_DOMAIN_MAP.get(x["slug"]) == domain)}
                            for domain, purpose in _API_DOMAIN_PURPOSE.items()],
                "live_connections_verified": 0,
                "note": "Official documentation inventory only; endpoint execution and runtime availability are not verified."}
    def list_domain_inventory(self):
        return [{**item, "api_domain_id": _API_DOMAIN_MAP.get(item["slug"], "SPECIALTY_AND_CROSS_PRODUCT"),
                 "domain_purpose": _API_DOMAIN_PURPOSE.get(_API_DOMAIN_MAP.get(item["slug"], ""), "Cross-product API surface.")}
                for item in list_official_api_surfaces()]
    def provider_metadata(self): return dict(GITHUB_API_ECOSYSTEM)

def get_manager(): return GitHubApiEcosystemManager()
__all__ = ["GitHubApiEcosystemManager", "get_manager"]
