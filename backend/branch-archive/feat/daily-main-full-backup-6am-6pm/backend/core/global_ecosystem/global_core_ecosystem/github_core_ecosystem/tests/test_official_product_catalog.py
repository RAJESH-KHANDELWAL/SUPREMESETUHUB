from ..official_product_catalog import list_official_products, get_official_product
def test_official_product_catalog_has_unique_slugs():
    items=list_official_products(); slugs=[x["slug"] for x in items]
    assert len(items)>=15 and len(slugs)==len(set(slugs))
def test_product_lookup_is_case_insensitive():
    assert get_official_product("COPILOT")["name"]=="GitHub Copilot"
def test_products_are_not_live_verified():
    assert all(x["status"]=="DOCUMENTED_NOT_RUNTIME_VERIFIED" for x in list_official_products())
