"""Report missing Adobe OAuth settings without exposing values."""

import os


def missing_settings(environment=None):
    values = os.environ if environment is None else environment
    return tuple(key for key in ("ADOBE_CLIENT_ID", "ADOBE_CLIENT_SECRET")
                 if not values.get(key, "").strip())
