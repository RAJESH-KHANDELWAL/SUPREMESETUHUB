"""Official GitHub API surface and REST resource inventory; metadata only."""
from copy import deepcopy

OFFICIAL_API_SURFACES = [
    {"slug":"rest","name":"GitHub REST API","base_url":"https://api.github.com","docs_url":"https://docs.github.com/en/rest","source_spec":"https://github.com/github/rest-api-description","source_format":"OpenAPI 3.0 and 3.1","status":"DOCUMENTED_NOT_RUNTIME_VERIFIED"},
    {"slug":"graphql","name":"GitHub GraphQL API","base_url":"https://api.github.com/graphql","docs_url":"https://docs.github.com/en/graphql","source_format":"GraphQL schema reference","status":"DOCUMENTED_NOT_RUNTIME_VERIFIED"},
    {"slug":"webhooks","name":"GitHub Webhooks","docs_url":"https://docs.github.com/en/webhooks","source_format":"Event and payload documentation","status":"DOCUMENTED_NOT_RUNTIME_VERIFIED"},
    {"slug":"authentication","name":"GitHub API Authentication","docs_url":"https://docs.github.com/en/rest/authentication","source_format":"Authentication and permission documentation","status":"DOCUMENTED_NOT_RUNTIME_VERIFIED"},
    {"slug":"apps","name":"GitHub Apps API","docs_url":"https://docs.github.com/en/apps","source_format":"GitHub Apps and installation API documentation","status":"DOCUMENTED_NOT_RUNTIME_VERIFIED"},
    {"slug":"repositories","name":"Repositories API","docs_url":"https://docs.github.com/en/rest/repos","source_format":"REST endpoint category","status":"DOCUMENTED_NOT_RUNTIME_VERIFIED"},
    {"slug":"issues","name":"Issues API","docs_url":"https://docs.github.com/en/rest/issues","source_format":"REST endpoint category","status":"DOCUMENTED_NOT_RUNTIME_VERIFIED"},
    {"slug":"pull_requests","name":"Pull Requests API","docs_url":"https://docs.github.com/en/rest/pulls","source_format":"REST endpoint category","status":"DOCUMENTED_NOT_RUNTIME_VERIFIED"},
    {"slug":"actions","name":"Actions API","docs_url":"https://docs.github.com/en/rest/actions","source_format":"REST endpoint category","status":"DOCUMENTED_NOT_RUNTIME_VERIFIED"},
    {"slug":"checks","name":"Checks API","docs_url":"https://docs.github.com/en/rest/checks","source_format":"REST endpoint category","status":"DOCUMENTED_NOT_RUNTIME_VERIFIED"},
    {"slug":"security","name":"GitHub Security APIs","docs_url":"https://docs.github.com/en/rest/code-scanning","source_format":"REST security endpoint categories","status":"DOCUMENTED_NOT_RUNTIME_VERIFIED"},
    {"slug":"organizations","name":"Organizations and Teams APIs","docs_url":"https://docs.github.com/en/rest/orgs","source_format":"REST endpoint category","status":"DOCUMENTED_NOT_RUNTIME_VERIFIED"},
]

REST_RESOURCE_GROUPS = [
    {"slug":"activity","name":"Activity","docs_url":"https://docs.github.com/en/rest/activity"},
    {"slug":"billing","name":"Billing","docs_url":"https://docs.github.com/en/rest/billing"},
    {"slug":"code_scanning","name":"Code scanning","docs_url":"https://docs.github.com/en/rest/code-scanning"},
    {"slug":"code_security","name":"Code security","docs_url":"https://docs.github.com/en/rest/code-security"},
    {"slug":"codespaces","name":"Codespaces","docs_url":"https://docs.github.com/en/rest/codespaces"},
    {"slug":"copilot","name":"Copilot","docs_url":"https://docs.github.com/en/rest/copilot"},
    {"slug":"dependabot","name":"Dependabot","docs_url":"https://docs.github.com/en/rest/dependabot"},
    {"slug":"dependency_graph","name":"Dependency graph","docs_url":"https://docs.github.com/en/rest/dependency-graph"},
    {"slug":"enterprise_admin","name":"Enterprise administration","docs_url":"https://docs.github.com/en/rest/enterprise-admin"},
    {"slug":"gists","name":"Gists","docs_url":"https://docs.github.com/en/rest/gists"},
    {"slug":"git","name":"Git database","docs_url":"https://docs.github.com/en/rest/git"},
    {"slug":"gitignore","name":"Gitignore","docs_url":"https://docs.github.com/en/rest/gitignore"},
    {"slug":"interactions","name":"Interactions","docs_url":"https://docs.github.com/en/rest/interactions"},
    {"slug":"licenses","name":"Licenses","docs_url":"https://docs.github.com/en/rest/licenses"},
    {"slug":"markdown","name":"Markdown","docs_url":"https://docs.github.com/en/rest/markdown"},
    {"slug":"meta","name":"Meta","docs_url":"https://docs.github.com/en/rest/meta"},
    {"slug":"migrations","name":"Migrations","docs_url":"https://docs.github.com/en/rest/migrations"},
    {"slug":"packages","name":"Packages","docs_url":"https://docs.github.com/en/rest/packages"},
    {"slug":"projects","name":"Projects","docs_url":"https://docs.github.com/en/rest/projects"},
    {"slug":"rate_limit","name":"Rate limit","docs_url":"https://docs.github.com/en/rest/rate-limit"},
    {"slug":"reactions","name":"Reactions","docs_url":"https://docs.github.com/en/rest/reactions"},
    {"slug":"search","name":"Search","docs_url":"https://docs.github.com/en/rest/search"},
    {"slug":"secret_scanning","name":"Secret scanning","docs_url":"https://docs.github.com/en/rest/secret-scanning"},
    {"slug":"security_advisories","name":"Security advisories","docs_url":"https://docs.github.com/en/rest/security-advisories"},
    {"slug":"teams","name":"Teams","docs_url":"https://docs.github.com/en/rest/teams"},
    {"slug":"users","name":"Users","docs_url":"https://docs.github.com/en/rest/users"},
    {"slug":"deployments","name":"Deployments","docs_url":"https://docs.github.com/en/rest/deployments"},
    {"slug":"pages","name":"Pages","docs_url":"https://docs.github.com/en/rest/pages"},
    {"slug":"releases","name":"Releases","docs_url":"https://docs.github.com/en/rest/repos"},
]
def list_official_api_surfaces():
    return deepcopy(OFFICIAL_API_SURFACES)
def get_official_api_surface(slug):
    key = str(slug).strip().casefold().replace("-", "_")
    return next((deepcopy(item) for item in OFFICIAL_API_SURFACES if item["slug"] == key), None)
def list_rest_resource_groups():
    return deepcopy(REST_RESOURCE_GROUPS)
def get_rest_resource_group(slug):
    key = str(slug).strip().casefold().replace("-", "_")
    return next((deepcopy(item) for item in REST_RESOURCE_GROUPS if item["slug"] == key), None)
