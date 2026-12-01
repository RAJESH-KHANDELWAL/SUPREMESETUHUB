from .official_api_catalog import list_official_api_surfaces, get_official_api_surface
def test_api_surface_catalog_has_unique_slugs():
    items=list_official_api_surfaces(); slugs=[x["slug"] for x in items]
    assert len(items)>=10 and len(slugs)==len(set(slugs))
def test_rest_and_graphql_are_separate_surfaces():
    assert get_official_api_surface("rest")["source_format"].startswith("OpenAPI")
    assert "GraphQL" in get_official_api_surface("graphql")["name"]
def test_catalog_does_not_claim_runtime_verification():
    assert all(x["status"]=="DOCUMENTED_NOT_RUNTIME_VERIFIED" for x in list_official_api_surfaces())
