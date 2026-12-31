"""Public exports for the relationship category manager."""
from .manager import EntityRelationshipCategoryCoreManager, ValidationError, get_manager

RelationshipModuleManager = EntityRelationshipCategoryCoreManager
__all__ = ["RelationshipModuleManager", "ValidationError", "get_manager"]
