"""Namespaced Google provider configuration service."""

import os

from ..service import GlobalConfigService
from .models import GoogleConfig
from .policies import validate_google_config


def _parse_environment_value(key, value):
    if key == "enabled":
        normalized = str(value).strip().lower()
        if normalized in ("1", "true", "yes", "on"):
            return True
        if normalized in ("0", "false", "no", "off"):
            return False
        return value
    if key in ("request_timeout_seconds", "max_retries"):
        try:
            return int(value)
        except (TypeError, ValueError):
            return value
    return value


class GoogleConfigService:
    def __init__(self, overrides=None, environ=None):
        defaults = dict(GoogleConfig().as_dict())
        source = os.environ if environ is None else environ
        prefix = "GOOGLE_"
        env_overrides = {
            key[len(prefix):].lower(): _parse_environment_value(key[len(prefix):].lower(), value)
            for key, value in source.items()
            if key.startswith(prefix)
        }
        merged_overrides = dict(overrides or {})
        merged_overrides.update(env_overrides)
        self._service = GlobalConfigService(
            defaults=defaults,
            overrides=merged_overrides,
            env_prefix="",
            environ={},
            namespace="google",
        )

    def get(self, key, default=None):
        return self._service.get(key, default)

    def snapshot(self):
        base = self._service.snapshot()
        errors = tuple(base.errors) + validate_google_config(self._service._values)
        return {
            "namespace": "google",
            "values": dict(base.values),
            "source": "environment" if self._service._values != dict(GoogleConfig().as_dict()) else base.source,
            "valid": not errors,
            "errors": list(errors),
        }

    def diagnostics(self):
        result = self._service.diagnostics()
        result.update({"namespace": "google", "configuration_valid": self.snapshot()["valid"]})
        return result
