"""Cross-layer Google Cloud identity index; product catalogue lives in backend.cloud."""
from .manager import GoogleCloudCrossLayerManager, get_catalog_scope

__all__ = ["GoogleCloudCrossLayerManager", "get_catalog_scope"]
