"""Capability catalog for Google provider configuration.

Credentials are referenced by a local path or runtime identity; secret material is
never stored in defaults or emitted in diagnostics.
"""

GOOGLE_CONFIG_CAPABILITIES = {
    "project_configuration": "Configure the Google Cloud project identifier.",
    "location_configuration": "Set default Google Cloud region and resource location.",
    "credential_reference": "Reference application credentials without embedding secret material.",
    "runtime_controls": "Configure integration enablement, request timeout, and retry limits.",
    "environment_isolation": "Separate development, testing, staging, and production settings.",
    "validation": "Validate supported environments, project IDs, and operational limits.",
    "secret_protection": "Redact secret-like values from configuration snapshots and diagnostics.",
}


def get_google_config_catalog():
    return {
        "name": "GOOGLE CONFIG ECOSYSTEM",
        "namespace": "google",
        "version": "1.0",
        "capabilities": dict(GOOGLE_CONFIG_CAPABILITIES),
    }
