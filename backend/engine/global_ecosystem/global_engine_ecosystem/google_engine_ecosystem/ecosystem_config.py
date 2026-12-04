"""Google Engine Ecosystem configuration."""
from pathlib import Path
PACKAGE_ROOT = Path(__file__).resolve().parent
LAYER = "ENGINE"
DEFAULT_MODE = "offline"
ALLOW_LIVE_MUTATIONS = False
OFFICIAL_SOURCE_POLICY = "google_owned_primary_sources_only"
VERIFICATION_STATES = ("OFFICIAL_VERIFIED", "OFFICIAL_CANDIDATE", "REPOSITORY_DEFINED", "PENDING_VERIFICATION")
