# Global WiFi Provider Ecosystem

**Canonical path:** `backend/provider/global_ecosystem/global_provider_ecosystem/wifi/global_ecosystem/global_wifi_provider_ecosystem/`

## Purpose
Provider-specific catalog and adapter boundary for WiFi platforms, operating systems, routers, hotspots and managed/public WiFi services.

## Provider areas
- `google/`
- `android/`
- `apple/`
- `microsoft/`
- `linux/`
- `router/`
- `hotspot/`
- `public_wifi/`
- `adapters/`
- `integrations/`

## Provider verification policy
A provider name in this catalog means only that the integration boundary is planned. It does not mean an official API exists or that a live integration has been tested. Each adapter must document its official source, supported operations, permissions and test evidence before being marked verified.

## Security
- Only manage networks, devices and routers with explicit authorization.
- Never retrieve or expose third-party WiFi passwords.
- Never commit credentials. Use a secret manager and references only.
- Do not mark a provider live until official documentation and authorized integration tests pass.

## Status
Architecture scaffold; live provider integrations are not verified.
