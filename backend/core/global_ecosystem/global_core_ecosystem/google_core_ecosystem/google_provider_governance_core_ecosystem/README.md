# PROVIDER GOVERNANCE

**Google Core domain ID:** `PROVIDER_GOVERNANCE`  
**Shared runtime:** `../domain_runtime.py`

This package exposes a domain-scoped, read-only view of the canonical Google offering inventory.

- `manager.py` provides the domain manager and its discovery methods.
- `__init__.py` exports the stable package interface.
- Product-specific implementation remains in the existing `google_*_core_ecosystem/` packages.
- OAuth, API transport, persistence, background jobs and UI remain owned by their dedicated layers.

A listed offering or capability does not imply account entitlement, authorization, API availability or a live provider connection.

## Official Google policy references

The following links are a locally maintained reference index, not Google-authored documentation:

- Google APIs Terms of Service: https://developers.google.com/terms
- Google API Services User Data Policy: https://developers.google.com/terms/api-services-user-data-policy
- Google OAuth 2.0 Policies: https://developers.google.com/identity/protocols/oauth2/policies
- Google Cloud Terms: https://cloud.google.com/terms

The existing manager and package interface are SUPREMESETUHUB internal implementation, not official Google data. Retain them until dependent imports are migrated and tested. Do not add new internal runtime code to this package. Source content verification remains pending.
