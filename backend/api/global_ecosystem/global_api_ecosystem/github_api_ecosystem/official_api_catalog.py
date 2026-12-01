"""Official GitHub API surface inventory; catalogue metadata only."""
from copy import deepcopy
OFFICIAL_API_SURFACES = [
    {"slug":"rest","name":"GitHub REST API","base_url":"https://api.github.com","docs_url":"https://docs.github.com/en/rest","source_spec":"https://github.com/github/rest-api-description","source_format":"OpenAPI 3.0 and 3.1","status":"DOCUMENTED_NOT_RUNTIME_VERIFIED"},
    {"slug":"graphql","name":"GitHub GraphQL API","base_url":"https://api.github.com/graphql","docs_url":"https://docs.github.com/en/graphql","source_spec":"https://docs.github.com/en/graphql/reference","source_format":"GraphQL schema reference","status":"DOCUMENTED_NOT_RUNTIME_VERIFIED"},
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
def list_official_api_surfaces():
    return deepcopy(OFFICIAL_API_SURFACES)
def get_official_api_surface(slug):
    key = str(slug).strip().casefold().replace("-", "_")
    return next((deepcopy(item) for item in OFFICIAL_API_SURFACES if item["slug"] == key), None)
