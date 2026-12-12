"""GitHub Core domain taxonomy and provider work map.

Classification is derived from the repository's registered GitHub product families.
It describes product ownership, not API availability, entitlement or live connectivity.
"""
from __future__ import annotations

from collections import Counter
from copy import deepcopy
from typing import Any

from .product_catalog import list_github_offerings

DOMAIN_DEFINITIONS: dict[str, dict[str, str]] = {
    "PLATFORM_GOVERNANCE": {"name": "Platform Governance", "purpose": "GitHub provider identity, product registration, plans, lifecycle and governance."},
    "SOURCE_CODE_AND_REPOSITORIES": {"name": "Source Code and Repositories", "purpose": "Git repositories, source control, repository metadata and code hosting."},
    "PLANNING_AND_COLLABORATION": {"name": "Planning and Collaboration", "purpose": "Issues, projects, pull requests, reviews and team collaboration."},
    "DEVELOPER_PLATFORM_AND_CLIENTS": {"name": "Developer Platform and Clients", "purpose": "GitHub CLI, desktop clients, developer tooling and extensibility."},
    "CI_CD_AND_AUTOMATION": {"name": "CI/CD and Automation", "purpose": "GitHub Actions, workflows, runners, checks and automation."},
    "AI_DEVELOPMENT_AND_QUALITY": {"name": "AI Development and Code Quality", "purpose": "GitHub Copilot, code quality, code review assistance and developer intelligence."},
    "SECURITY_AND_COMPLIANCE": {"name": "Security and Compliance", "purpose": "Code security, secret protection, Dependabot, vulnerability management and compliance."},
    "PACKAGES_AND_ARTIFACTS": {"name": "Packages and Artifacts", "purpose": "Package registries, artifact storage and software supply-chain outputs."},
    "CLOUD_DEVELOPMENT_ENVIRONMENTS": {"name": "Cloud Development Environments", "purpose": "Codespaces, cloud workspaces and hosted development environments."},
    "PUBLISHING_AND_DISTRIBUTION": {"name": "Publishing and Distribution", "purpose": "GitHub Pages, releases, marketplace and software distribution."},
    "IDENTITY_AND_ENTERPRISE_ADMIN": {"name": "Identity and Enterprise Administration", "purpose": "Organizations, authentication, enterprise controls, billing and account administration."},
    "COMMUNITY_AND_SPONSORSHIP": {"name": "Community and Sponsorship", "purpose": "Open-source community, discovery, sponsorship and contributor engagement."},
    "SPECIALTY_AND_CROSS_PRODUCT": {"name": "Specialty and Cross-product Services", "purpose": "Registered GitHub families spanning multiple domains or awaiting explicit classification."},
}

_FAMILY_DOMAIN = {
    "actions": "CI_CD_AND_AUTOMATION", "checks": "CI_CD_AND_AUTOMATION",
    "repositories": "SOURCE_CODE_AND_REPOSITORIES", "git": "SOURCE_CODE_AND_REPOSITORIES",
    "issues": "PLANNING_AND_COLLABORATION", "pull_requests": "PLANNING_AND_COLLABORATION",
    "projects": "PLANNING_AND_COLLABORATION", "discussions": "PLANNING_AND_COLLABORATION",
    "graphql": "DEVELOPER_PLATFORM_AND_CLIENTS", "rest": "DEVELOPER_PLATFORM_AND_CLIENTS",
    "cli": "DEVELOPER_PLATFORM_AND_CLIENTS", "desktop": "DEVELOPER_PLATFORM_AND_CLIENTS",
    "apps": "DEVELOPER_PLATFORM_AND_CLIENTS", "webhooks": "DEVELOPER_PLATFORM_AND_CLIENTS",
    "authentication": "IDENTITY_AND_ENTERPRISE_ADMIN", "organizations": "IDENTITY_AND_ENTERPRISE_ADMIN",
    "enterprise": "IDENTITY_AND_ENTERPRISE_ADMIN", "billing": "IDENTITY_AND_ENTERPRISE_ADMIN",
    "security": "SECURITY_AND_COMPLIANCE", "advanced_security": "SECURITY_AND_COMPLIANCE",
    "code_security": "SECURITY_AND_COMPLIANCE", "secret_protection": "SECURITY_AND_COMPLIANCE",
    "dependabot": "SECURITY_AND_COMPLIANCE",
    "packages": "PACKAGES_AND_ARTIFACTS", "codespaces": "CLOUD_DEVELOPMENT_ENVIRONMENTS",
    "pages": "PUBLISHING_AND_DISTRIBUTION", "marketplace": "PUBLISHING_AND_DISTRIBUTION",
    "releases": "PUBLISHING_AND_DISTRIBUTION",
    "copilot": "AI_DEVELOPMENT_AND_QUALITY", "code_quality": "AI_DEVELOPMENT_AND_QUALITY",
    "sponsors": "COMMUNITY_AND_SPONSORSHIP",
}

DOMAIN_CORE_PACKAGES = {
    "PLATFORM_GOVERNANCE": "github_core_ecosystem",
    "SOURCE_CODE_AND_REPOSITORIES": "github_repositories_core_ecosystem",
    "PLANNING_AND_COLLABORATION": "github_issues_core_ecosystem",
    "DEVELOPER_PLATFORM_AND_CLIENTS": "github_apps_core_ecosystem",
    "CI_CD_AND_AUTOMATION": "github_actions_core_ecosystem",
    "AI_DEVELOPMENT_AND_QUALITY": "github_code_quality_core_ecosystem",
    "SECURITY_AND_COMPLIANCE": "github_advanced_security_core_ecosystem",
    "PACKAGES_AND_ARTIFACTS": "github_packages_core_ecosystem",
    "CLOUD_DEVELOPMENT_ENVIRONMENTS": "github_codespaces_core_ecosystem",
    "PUBLISHING_AND_DISTRIBUTION": "github_pages_core_ecosystem",
    "IDENTITY_AND_ENTERPRISE_ADMIN": "github_organizations_core_ecosystem",
    "COMMUNITY_AND_SPONSORSHIP": "github_sponsors_core_ecosystem",
    "SPECIALTY_AND_CROSS_PRODUCT": "github_core_ecosystem",
}

def list_github_domain_inventory() -> list[dict[str, Any]]:
    inventory = []
    for offering in list_github_offerings():
        family = str(offering.get("family", "")).casefold()
        domain_id = _FAMILY_DOMAIN.get(family, "SPECIALTY_AND_CROSS_PRODUCT")
        definition = DOMAIN_DEFINITIONS[domain_id]
        inventory.append({**offering, "core_domain_id": domain_id,
                          "core_domain_name": definition["name"],
                          "domain_assignment": "FAMILY_RULE" if family in _FAMILY_DOMAIN else "SPECIALTY_REVIEW_REQUIRED"})
    return inventory

def github_domain_summary() -> dict[str, Any]:
    inventory = list_github_domain_inventory()
    counts = Counter(item["core_domain_id"] for item in inventory)
    unmapped = sorted({str(x.get("family", "")) for x in inventory if x["domain_assignment"] != "FAMILY_RULE"})
    return {"success": True, "domain_count": len(DOMAIN_DEFINITIONS),
            "offering_count": len(inventory), "assigned_offering_count": len(inventory),
            "specialty_review_families": unmapped,
            "domains": [{"domain_id": key, **value, "core_package": DOMAIN_CORE_PACKAGES[key],
                         "offering_count": counts.get(key, 0)} for key, value in DOMAIN_DEFINITIONS.items()],
            "live_connections_verified": 0,
            "note": "Core classification only; it does not establish API coverage, entitlement, authorization or live connectivity."}

def github_provider_work_map() -> dict[str, Any]:
    summary = github_domain_summary()
    return {"success": True, "provider": "github", "provider_name": "GitHub",
            "work_domains": summary["domains"], "domain_count": summary["domain_count"],
            "offering_count": summary["offering_count"],
            "source": "GitHub official product and feature documentation; repository product-family registry.",
            "live_connections_verified": 0}

__all__ = ["DOMAIN_DEFINITIONS", "DOMAIN_CORE_PACKAGES", "list_github_domain_inventory", "github_domain_summary", "github_provider_work_map"]
