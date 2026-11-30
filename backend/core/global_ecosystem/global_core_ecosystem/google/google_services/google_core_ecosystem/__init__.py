"""Canonical Google Services -> Google Core Ecosystem entry point.

The established implementation remains in the legacy package during this
compatibility phase; this namespace exposes its public interface without
moving product modules or breaking existing imports.
"""

from backend.core.global_ecosystem.global_core_ecosystem.google_core_ecosystem import *  # noqa: F401,F403
from backend.core.global_ecosystem.global_core_ecosystem.google_core_ecosystem import __all__

LAYER = "CORE"
PROVIDER_ID = "google"
ECOSYSTEM_ID = "GOOGLE-CORE-ECOSYSTEM"

__all__ = [*__all__, "LAYER", "PROVIDER_ID", "ECOSYSTEM_ID"]
