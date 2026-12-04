# GOOGLE API — OFFICIAL DISCOVERY CATALOG

This package parses Google's official API Discovery Directory and preserves the API ID, name, version, title, discovery REST URL, documentation URL and preferred-version flag.

Official sources:
- https://www.googleapis.com/discovery/v1/apis
- https://developers.google.com/discovery/v1/getting_started
- https://developers.google.com/workspace/products
- https://developers.google.com/maps/apis

The parser accepts a JSON payload supplied by a caller. It performs no network request, does not invent endpoints/scopes, and does not enable, authorize or live-test APIs. Directory presence is not proof of project enablement or entitlement.
