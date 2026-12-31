"""Configuration for fictional, non-explicit virtual-world experiences."""
from dataclasses import dataclass


@dataclass(frozen=True)
class CoreConfig:
    system_name: str = 'MUKTI MAHAL'
    default_locale: str = 'hi-IN'
    schema_version: int = 1
    content_scope: str = 'non_explicit_fiction_and_education'


DEFAULT_CONFIG = CoreConfig()
