"""Official GitHub product and platform-feature inventory; metadata only."""
from copy import deepcopy
OFFICIAL_PRODUCTS = [
    {"slug": "copilot", "name": "GitHub Copilot", "description": "AI development assistant", "kind": "product", "docs_url": "https://docs.github.com/en/copilot", "status": "DOCUMENTED_NOT_RUNTIME_VERIFIED"},
    {"slug": "actions", "name": "GitHub Actions", "description": "CI/CD and workflow automation", "kind": "product", "docs_url": "https://docs.github.com/en/actions", "status": "DOCUMENTED_NOT_RUNTIME_VERIFIED"},
    {"slug": "codespaces", "name": "GitHub Codespaces", "description": "Cloud development environments", "kind": "product", "docs_url": "https://docs.github.com/en/codespaces", "status": "DOCUMENTED_NOT_RUNTIME_VERIFIED"},
    {"slug": "packages", "name": "GitHub Packages", "description": "Package hosting and distribution", "kind": "product", "docs_url": "https://docs.github.com/en/packages", "status": "DOCUMENTED_NOT_RUNTIME_VERIFIED"},
    {"slug": "pages", "name": "GitHub Pages", "description": "Static website hosting", "kind": "product", "docs_url": "https://docs.github.com/en/pages", "status": "DOCUMENTED_NOT_RUNTIME_VERIFIED"},
    {"slug": "advanced_security", "name": "GitHub Advanced Security", "description": "Security product family", "kind": "product_family", "docs_url": "https://docs.github.com/en/get-started/learning-about-github/about-github-advanced-security", "status": "DOCUMENTED_NOT_RUNTIME_VERIFIED"},
    {"slug": "code_security", "name": "GitHub Code Security", "description": "Code scanning and dependency security", "kind": "product", "docs_url": "https://docs.github.com/en/code-security", "status": "DOCUMENTED_NOT_RUNTIME_VERIFIED"},
    {"slug": "secret_protection", "name": "GitHub Secret Protection", "description": "Secret scanning and protection", "kind": "product", "docs_url": "https://docs.github.com/en/code-security/secret-scanning", "status": "DOCUMENTED_NOT_RUNTIME_VERIFIED"},
    {"slug": "code_quality", "name": "GitHub Code Quality", "description": "Code quality analysis", "kind": "product", "docs_url": "https://docs.github.com/en/code-quality", "status": "DOCUMENTED_NOT_RUNTIME_VERIFIED"},
    {"slug": "enterprise_cloud", "name": "GitHub Enterprise Cloud", "description": "Cloud enterprise platform", "kind": "plan_platform", "docs_url": "https://docs.github.com/en/enterprise-cloud", "status": "DOCUMENTED_NOT_RUNTIME_VERIFIED"},
    {"slug": "enterprise_server", "name": "GitHub Enterprise Server", "description": "Self-hosted enterprise platform", "kind": "plan_platform", "docs_url": "https://docs.github.com/en/enterprise-server", "status": "DOCUMENTED_NOT_RUNTIME_VERIFIED"},
    {"slug": "issues", "name": "GitHub Issues", "description": "Issue and work tracking", "kind": "platform_feature", "docs_url": "https://docs.github.com/en/issues", "status": "DOCUMENTED_NOT_RUNTIME_VERIFIED"},
    {"slug": "projects", "name": "GitHub Projects", "description": "Project planning and tracking", "kind": "platform_feature", "docs_url": "https://docs.github.com/en/issues/planning-and-tracking-with-projects", "status": "DOCUMENTED_NOT_RUNTIME_VERIFIED"},
    {"slug": "discussions", "name": "GitHub Discussions", "description": "Community conversations", "kind": "platform_feature", "docs_url": "https://docs.github.com/en/discussions", "status": "DOCUMENTED_NOT_RUNTIME_VERIFIED"},
    {"slug": "apps", "name": "GitHub Apps", "description": "Platform integrations and app model", "kind": "developer_platform", "docs_url": "https://docs.github.com/en/apps", "status": "DOCUMENTED_NOT_RUNTIME_VERIFIED"},
    {"slug": "models", "name": "GitHub Models", "description": "AI model discovery and inference tooling", "kind": "product", "docs_url": "https://docs.github.com/en/github-models", "status": "DOCUMENTED_NOT_RUNTIME_VERIFIED"},
    {"slug": "desktop", "name": "GitHub Desktop", "description": "Desktop Git client", "kind": "client_app", "docs_url": "https://docs.github.com/en/desktop", "status": "DOCUMENTED_NOT_RUNTIME_VERIFIED"},
    {"slug": "cli", "name": "GitHub CLI", "description": "Command-line client", "kind": "client_app", "docs_url": "https://cli.github.com/manual/", "status": "DOCUMENTED_NOT_RUNTIME_VERIFIED"},
    {"slug": "mobile", "name": "GitHub Mobile", "description": "Mobile client", "kind": "client_app", "docs_url": "https://docs.github.com/en/get-started/using-github/github-mobile", "status": "DOCUMENTED_NOT_RUNTIME_VERIFIED"},
    {"slug": "sponsors", "name": "GitHub Sponsors", "description": "Open-source funding program", "kind": "community_program", "docs_url": "https://docs.github.com/en/sponsors", "status": "DOCUMENTED_NOT_RUNTIME_VERIFIED"},
    {"slug": "education", "name": "GitHub Education", "description": "Education program and tools", "kind": "community_program", "docs_url": "https://education.github.com/", "status": "DOCUMENTED_NOT_RUNTIME_VERIFIED"},
]
def list_official_products():
    return deepcopy(OFFICIAL_PRODUCTS)
def get_official_product(slug):
    key = str(slug).strip().casefold().replace("-", "_")
    return next((deepcopy(item) for item in OFFICIAL_PRODUCTS if item["slug"] == key), None)
def official_product_summary():
    return {"provider":"github","source":"GitHub-owned documentation","product_count":len(OFFICIAL_PRODUCTS),"products":[x["slug"] for x in OFFICIAL_PRODUCTS],"runtime_verified":False}
