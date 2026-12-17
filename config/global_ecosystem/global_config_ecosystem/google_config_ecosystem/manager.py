"""Lifecycle manager for Google provider configuration."""

from .catalog import get_google_config_catalog
from .service import GoogleConfigService


class GoogleConfigManager:
    def __init__(self, service=None):
        self.service = service or GoogleConfigService()

    def initialize(self):
        return self.service.snapshot()

    def get(self, key, default=None):
        return self.service.get(key, default)

    def diagnostics(self):
        return self.service.diagnostics()

    def catalog(self):
        return get_google_config_catalog()
