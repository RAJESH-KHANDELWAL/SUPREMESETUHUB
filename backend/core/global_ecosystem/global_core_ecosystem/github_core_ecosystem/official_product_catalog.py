"""Official GitHub product and platform-feature inventory; metadata only."""
from copy import deepcopy

OFFICIAL_PRODUCTS = [
    {"slug":"copilot","name":"GitHub Copilot","description":"AI development assistant","kind":"product","docs_url":"https://docs.github.com/en/copilot","status":"DOCUMENTED_NOT_RUNTIME_VERIFIED"},
    {"slug":"actions","name":"GitHub Actions","description":"CI/CD and workflow automation","kind":"product","docs_url":"https://docs.github.com/en/actions","status":"DOCUMENTED_NOT_RUNTIME_VERIFIED"},
    {"slug":"codespaces","name":"GitHub Codespaces","description":"Cloud development environments","kind":"product","docs_url":"https://docs.github.com/en/codespaces","status":"DOCUMENTED_NOT_RUNTIME_VERIFIED"},
    {"slug":"packages","name":"GitHub Packages","description":"Package hosting and distribution","kind":"product","docs_url":"https://docs.github.com/en/packages","status":"DOCUMENTED_NOT_RUNTIME_VERIFIED"},
    {"slug":"pages","name":"GitHub Pages","description":"Static website hosting","kind":"product","docs_url":"https://docs.github.com/en/pages","status":"DOCUMENTED_NOT_RUNTIME_VERIFIED"},
    {"slug":"advanced_security","name":"GitHub Advanced Security","description":"Security product family","kind":"product_family","docs_url":"https://docs.github.com/en/get-started/learning-about-github/about-github-advanced-security","status":"DOCUMENTED_NOT_RUNTIME_VERIFIED"},
    {"slug":"code_security","name":"GitHub Code Security","description":"Code scanning and dependency security","kind":"product","docs_url":"https://docs.github.com/en/code-security","status":"DOCUMENTED_NOT_RUNTIME_VERIFIED"},
    {"slug":"secret_protection","name":"GitHub Secret Protection","description":"Secret scanning and protection","kind":"product","docs_url":"https://docs.github.com/en/code-security/secret-scanning","status":"DOCUMENTED_NOT_RUNTIME_VERIFIED"},
    {"slug":"code_quality","name":"GitHub Code Quality","description":"Code quality analysis","kind":"product","docs_url":"https://docs.github.com/en/code-quality","status":"DOCUMENTED_NOT_RUNTIME_VERIFIED"},
    {"slug":"enterprise_cloud","name":"GitHub Enterprise Cloud","description":"Cloud enterprise platform","kind":"plan_platform","docs_url":"https://docs.github.com/en/enterprise-cloud","status":"DOCUMENTED_NOT_RUNTIME_VERIFIED"},
    {"slug":"enterprise_server","name":"GitHub Enterprise Server","description":"Self-hosted enterprise platform","kind":"plan_platform","docs_url":"https://docs.github.com/en/enterprise-server","status":"DOCUMENTED_NOT_RUNTIME_VERIFIED"},
    {"slug":"issues","name":"GitHub Issues","description":"Issue and work tracking","kind":"platform_feature","docs_url":"https://docs.github.com/en/issues","status":"DOCUMENTED_NOT_RUNTIME_VERIFIED"},
    {"slug":"projects","name":"GitHub Projects","description":"Project planning and tracking","kind":"platform_feature","docs_url":"https://docs.github.com/en/issues/planning-and-tracking-with-projects","status":"DOCUMENTED_NOT_RUNTIME_VERIFIED"},
    {"slug":"discussions","name":"GitHub Discussions","description":"Community conversations","kind":"platform_feature","docs_url":"https://docs.github.com/en/discussions","status":"DOCUMENTED_NOT_RUNTIME_VERIFIED"},
    {"slug":"apps","name":"GitHub Apps","description":"Platform integrations and app model","kind":"developer_platform","docs_url":"https://docs.github.com/en/apps","status":"DOCUMENTED_NOT_RUNTIME_VERIFIED"},
    {"slug":"models","name":"GitHub Models","description":"AI model discovery and inference tooling","kind":"product","docs_url":"https://docs.github.com/en/github-models","status":"DOCUMENTED_NOT_RUNTIME_VERIFIED"},
    {"slug":"desktop","name":"GitHub Desktop","description":"Desktop Git client","kind":"client_app","docs_url":"https://docs.github.com/en/desktop","status":"DOCUMENTED_NOT_RUNTIME_VERIFIED"},
    {"slug":"cli","name":"GitHub CLI","description":"Command-line client","kind":"client_app","docs_url":"https://cli.github.com/manual/","status":"DOCUMENTED_NOT_RUNTIME_VERIFIED"},
    {"slug":"mobile","name":"GitHub Mobile","description":"Mobile client","kind":"client_app","docs_url":"https://docs.github.com/en/get-started/using-github/github-mobile","status":"DOCUMENTED_NOT_RUNTIME_VERIFIED"},
    {"slug":"sponsors","name":"GitHub Sponsors","description":"Open-source funding program","kind":"community_program","docs_url":"https://docs.github.com/en/sponsors","status":"DOCUMENTED_NOT_RUNTIME_VERIFIED"},
    {"slug":"education","name":"GitHub Education","description":"Education program and tools","kind":"community_program","docs_url":"https://education.github.com/","status":"DOCUMENTED_NOT_RUNTIME_VERIFIED"},
    {"slug":"spark","name":"GitHub Spark","description":"Build and deploy intelligent apps","kind":"product","docs_url":"https://github.com/features/spark","status":"DOCUMENTED_NOT_RUNTIME_VERIFIED"},
    {"slug":"mcp_registry","name":"GitHub MCP Registry","description":"Discover MCP servers for Copilot and agents","kind":"platform_service","docs_url":"https://docs.github.com/en/copilot/concepts/customizations/mcp","status":"PUBLIC_PREVIEW"},
    {"slug":"sandbox","name":"GitHub Copilot Cloud Sandboxes","description":"Isolated cloud environments for Copilot sessions","kind":"product_feature","docs_url":"https://docs.github.com/en/copilot/concepts/security-governance-and-network-settings/about-cloud-sandboxes","status":"DOCUMENTED_NOT_RUNTIME_VERIFIED"},
    {"slug":"git_lfs","name":"Git Large File Storage","description":"Manage large files with Git LFS pointers","kind":"product_feature","docs_url":"https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-git-large-file-storage","status":"DOCUMENTED_NOT_RUNTIME_VERIFIED"},
    {"slug":"marketplace","name":"GitHub Marketplace","description":"Discover Actions and Apps that extend GitHub","kind":"platform_service","docs_url":"https://github.com/marketplace","status":"DOCUMENTED_NOT_RUNTIME_VERIFIED"},
]

OFFICIAL_FEATURES = [
    {"slug":"charts_insights","name":"Charts and insights","group":"plan","docs_url":"https://github.com/features"},
    {"slug":"repository_insights","name":"Repository insights","group":"plan","docs_url":"https://github.com/features"},
    {"slug":"copilot_cli","name":"Copilot CLI","group":"code","docs_url":"https://docs.github.com/en/copilot"},
    {"slug":"apis","name":"GitHub APIs","group":"code","docs_url":"https://docs.github.com/en/rest"},
    {"slug":"pull_requests","name":"Pull requests","group":"review","docs_url":"https://docs.github.com/en/pull-requests"},
    {"slug":"stacked_pull_requests","name":"Stacked pull requests","group":"review","docs_url":"https://github.com/features"},
    {"slug":"copilot_code_review","name":"Copilot code review","group":"review","docs_url":"https://docs.github.com/en/copilot"},
    {"slug":"protected_branches","name":"Protected branches","group":"review","docs_url":"https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository"},
    {"slug":"dependabot","name":"Dependabot","group":"secure","docs_url":"https://docs.github.com/en/code-security/dependabot"},
    {"slug":"copilot_autofix","name":"GitHub Copilot Autofix","group":"secure","docs_url":"https://docs.github.com/en/code-security/code-scanning"},
    {"slug":"code_scanning","name":"Code scanning","group":"secure","docs_url":"https://docs.github.com/en/code-security/code-scanning"},
    {"slug":"secret_scanning","name":"Secret scanning","group":"secure","docs_url":"https://docs.github.com/en/code-security/secret-scanning"},
    {"slug":"security_campaigns","name":"Security campaigns","group":"secure","docs_url":"https://docs.github.com/en/code-security"},
    {"slug":"repository_rules","name":"Repository rules","group":"secure","docs_url":"https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository"},
    {"slug":"webhooks","name":"Webhooks","group":"ship","docs_url":"https://docs.github.com/en/webhooks"},
    {"slug":"github_hosted_runners","name":"GitHub-hosted runners","group":"ship","docs_url":"https://docs.github.com/en/actions/using-github-hosted-runners"},
    {"slug":"self_hosted_runners","name":"Self-hosted runners","group":"ship","docs_url":"https://docs.github.com/en/actions/hosting-your-own-runners"},
    {"slug":"workflow_templates","name":"Workflow templates","group":"ship","docs_url":"https://docs.github.com/en/actions"},
]
def list_official_products():
    return deepcopy(OFFICIAL_PRODUCTS)
def get_official_product(slug):
    key = str(slug).strip().casefold().replace("-", "_")
    return next((deepcopy(item) for item in OFFICIAL_PRODUCTS if item["slug"] == key), None)
def list_official_features(group=None):
    items = OFFICIAL_FEATURES if group is None else [x for x in OFFICIAL_FEATURES if x["group"] == str(group).casefold()]
    return deepcopy(items)
def get_official_feature(slug):
    key = str(slug).strip().casefold().replace("-", "_")
    return next((deepcopy(item) for item in OFFICIAL_FEATURES if item["slug"] == key), None)
def official_product_summary():
    return {"provider":"github","source":"GitHub-owned product, pricing, features and documentation pages","product_count":len(OFFICIAL_PRODUCTS),"feature_count":len(OFFICIAL_FEATURES),"products":[x["slug"] for x in OFFICIAL_PRODUCTS],"runtime_verified":False}
