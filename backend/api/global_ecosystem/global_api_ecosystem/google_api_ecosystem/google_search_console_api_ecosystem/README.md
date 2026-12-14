# GOOGLE SEARCH CONSOLE API ECOSYSTEM

Parent: **GOOGLE API ECOSYSTEM**

Google Search Console REST adapter for property discovery, search performance queries, sitemap reads, and indexed-URL inspection.

## Implemented read operations

- `list_sites` and `get_site` use the Search Console Sites API.
- `query_search_analytics` uses the Search Analytics query endpoint with date-range and row pagination validation.
- `list_sitemaps` and `get_sitemap` use the Sitemaps API.
- `inspect_url` uses the separate URL Inspection API host and inspects the indexed version of a URL; it does not test live-page indexability.

## Authentication and prerequisites

- Read-only OAuth scope: `https://www.googleapis.com/auth/webmasters.readonly`.
- Every private Search Console API request requires an OAuth 2.0 access token.
- The authorized Google account must have the necessary Search Console permission for the property.
- The Search Console API must be enabled for the Google Cloud project where required.
- Store credentials only in environment variables or a managed secret store; never commit secrets or access tokens.
- This adapter does not implement OAuth consent, token refresh, property ownership verification, or live deployment setup.

## Status

Official REST contracts and the listed read operations are documented/implemented. Offline fake-transport tests do not establish Google authorization, API enablement, property access, quota availability, or live connectivity. `live_connection_verified` remains `false`.
