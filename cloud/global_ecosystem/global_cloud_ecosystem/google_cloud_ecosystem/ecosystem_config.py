"""Google Cloud Ecosystem configuration."""
from pathlib import Path
PACKAGE_ROOT = Path(__file__).resolve().parent
LAYER = "CLOUD"
DEFAULT_MODE = "offline"
ALLOW_LIVE_PROVISIONING = False
OFFICIAL_SOURCE_POLICY = "google_owned_primary_sources_only"
RECORD_TYPES = ("product", "api", "tool", "feature", "solution", "capability")
