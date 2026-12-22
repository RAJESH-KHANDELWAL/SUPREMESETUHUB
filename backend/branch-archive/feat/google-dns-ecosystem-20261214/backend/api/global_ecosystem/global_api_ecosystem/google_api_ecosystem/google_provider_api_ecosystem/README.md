# Google Provider API Ecosystem

## Purpose
This package exposes Google-owned public API directory metadata through Google's official API Discovery Service. It is the provider-level source boundary for Google API inventory inside the Google API Ecosystem.

## Official data boundary
Accepted provider facts are returned by Google's official Discovery Directory and Discovery Documents:
- API ID, name, version, title and description
- Discovery document URL and documentation URL
- preferred-version flag
- API base URLs, resources, schemas, methods, parameters, OAuth scopes and documented features when a Discovery Document supplies them

No GitHub data, repository metadata, pull requests, commits, CI/workflow records, runner data, or internal system metadata is accepted or emitted as provider data.

## Source and scope
- Directory: https://www.googleapis.com/discovery/v1/apis
- Documentation: https://developers.google.com/discovery/v1/getting_started
- Discovery document reference: https://developers.google.com/discovery/v1/reference/apis

The Discovery Directory contains APIs supported by Google's Discovery Service. It is not asserted to be a complete list of every Google API, product API, private API, RPC surface or API requiring separate product-specific documentation.

## Runtime behaviour
- Python delegates parsing to the existing canonical `official_catalog` parser to avoid duplicate implementations.
- PHP provides the equivalent parser and opt-in public directory fetcher.
- Fetching is explicit; importing the package or reading status makes no network request.
- The directory is public metadata. Fetching it does not authenticate to individual APIs, enable a Google Cloud API, establish OAuth consent, prove project entitlement, or verify live product API access.
- Do not infer undocumented scopes, methods, quota limits, pricing, availability or lifecycle.

## Validation
Run from the repository root:
```bash
python -m unittest backend.api.global_ecosystem.global_api_ecosystem.google_api_ecosystem.google_provider_api_ecosystem.test_provider_api
php backend/api/global_ecosystem/global_api_ecosystem/google_api_ecosystem/google_provider_api_ecosystem/test_provider_api.php
```
