"""Shared configuration for non-explicit fictional family and cultural stories."""
from dataclasses import dataclass

@dataclass(frozen=True)
class CoreConfiguration:
    schema_version: int = 1
    default_locale: str = "hi-IN"
    college_minimum_age: int = 20
    palace_ids: tuple[str, ...] = ("mukti_mahal", "model_mahal", "supreme_mahal")

DEFAULT_CONFIGURATION = CoreConfiguration()
