"""GLOBAL AI API ECOSYSTEM public interface."""
from .manager import GlobalAIAPIManager, get_manager
from .routes import router

__all__ = ["GlobalAIAPIManager", "get_manager", "router"]
