"""GOOGLE ENGINE ECOSYSTEM: provider execution and database-engine boundary."""
from .pipeline import GoogleProviderPipeline

LAYER = "ENGINE"
PROVIDER = "GOOGLE"

__all__ = ["GoogleProviderPipeline", "LAYER", "PROVIDER"]
