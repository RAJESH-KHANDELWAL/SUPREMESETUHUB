"""Official Google directory entry; API capability is not implied by product listing."""
PRODUCT = {"product_id": "chrome", "product_name": "Chrome", "category": "BROWSER", "source": "https://about.google/products/", "source_status": "OFFICIAL_DIRECTORY_LISTED", "api_status": "NOT_ASSESSED"}

def get_product():
    return dict(PRODUCT)
