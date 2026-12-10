"""AI ENGINE ECOSYSTEM package."""
LAYER = "ENGINE"
CATEGORY = "AI"
ECOSYSTEM_NAME = f"GLOBAL {CATEGORY.replace('_', ' ')} ENGINE ECOSYSTEM"
ECOSYSTEM_ID = f"GLOBAL-{CATEGORY.replace('_', '-')}-ENGINE-ECOSYSTEM"
from .manager import EcosystemEngineManager

__all__ = ["LAYER", "CATEGORY", "ECOSYSTEM_NAME", "ECOSYSTEM_ID", "EcosystemEngineManager"]
