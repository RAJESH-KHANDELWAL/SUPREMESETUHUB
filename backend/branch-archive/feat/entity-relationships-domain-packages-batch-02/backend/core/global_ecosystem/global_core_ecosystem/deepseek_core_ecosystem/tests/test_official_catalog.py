from deepseek_official_catalog import get_catalog

def test_official_catalog_has_three_products_and_fifteen_operations():
    catalog = get_catalog()
    assert catalog["product_count"] == 3
    assert catalog["api_family_count"] == 12
    assert catalog["api_operation_count"] == 15
    assert {item["id"] for item in catalog["model_catalogue"]["api_model_aliases"]} == {"deepseek-flash", "deepseek-v4-pro"}
