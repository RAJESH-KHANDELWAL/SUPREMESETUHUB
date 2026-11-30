# Apple Core Implementation Status

## Official inventory snapshot (2026-11-30)
- Official Apple Developer Technologies page represented in the registry by 7 normalized categories.
- Inventory includes languages/frameworks, developer tools, system capabilities, commerce, privacy/security, media/services, and graphics/games/spatial technologies.
- The inventory is a documented-page snapshot, not a claim to enumerate every Apple SDK symbol, private API, or consumer-facing Apple service.
- Python and PHP registry managers read the same `official_inventory.json` source.

## API classification
- API inventory contains 11 documented API/protocol/framework integration families.
- Each entry carries a classification and transport so native SDKs and platform integrations are not mislabeled as REST APIs.
- Python and PHP API managers read the same `official_api_inventory.json` source.
- StoreKit is classified as a native client framework; Apple Pay as a platform SDK/payment integration; APNs as HTTP/2 provider API; WeatherKit and Apple Maps Server as REST APIs.

## Validation boundaries
- Catalog metadata only; no Apple credentials, entitlements, merchant accounts, device enrollment, or live API calls are configured.
- Official inventory coverage is limited to the Apple Developer Technologies page snapshot and the API families listed in the API inventory. Broader consumer Apple services and full API-reference symbol enumeration remain separate audit scopes.
- GitHub CI must validate the committed files before this work is considered merged.
