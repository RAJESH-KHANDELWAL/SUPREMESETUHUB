"""Global Continuous Integration ecosystem package.

Canonical category registry for repository-wide CI components.
Provider-specific (Google/Adobe), backend-specific, and infrastructure CI
remain in their separately managed ecosystems unless explicitly integrated.
"""

GLOBAL_CI_CATEGORIES = (
    "core",
    "api",
    "engine",
    "provider",
    "server",
    "cloud",
    "storage",
    "config",
    "integration",
    "dns",
    "monitoring",
    "model",
    "database",
)
