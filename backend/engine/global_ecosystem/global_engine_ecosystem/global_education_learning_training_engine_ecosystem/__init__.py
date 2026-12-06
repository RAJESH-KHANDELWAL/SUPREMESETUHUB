"""Independent ENGINE orchestration for global education learning training."""
from .engine import DomainEngine, create_engine
from .manager import EcosystemEngineManager

LAYER = "ENGINE"
__all__ = ["DomainEngine", "EcosystemEngineManager", "create_engine", "LAYER"]
