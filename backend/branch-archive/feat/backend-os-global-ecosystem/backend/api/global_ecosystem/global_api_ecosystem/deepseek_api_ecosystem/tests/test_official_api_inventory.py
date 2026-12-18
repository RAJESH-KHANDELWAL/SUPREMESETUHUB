from deepseek_api_ecosystem import list_deepseek_api_ecosystems

def test_official_api_inventory_lists_documented_families():
    result = list_deepseek_api_ecosystems()
    assert result["success"] is True
    assert result["count"] == 12
    assert result["live_connection_verified"] is False
