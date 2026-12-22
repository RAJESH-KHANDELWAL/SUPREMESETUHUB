# Global WiFi Config Ecosystem

**Canonical path:** `backend/config/global_ecosystem/global_config_ecosystem/global_wifi_config_ecosystem/`

## Purpose
Owns validated WiFi settings, policy profiles, device/router configuration references and safe configuration lifecycle.

## Responsibilities
- `network_config/`
- `device_config/`
- `router_config/`
- `security_config/`
- `authentication_config/`
- `policy_config/`
- `backup_config/`
- `validation/`

## Runtime boundary
This package provides the WiFi architecture, catalogs and contracts. It does not claim live WiFi scanning, password extraction, device control or router integration until a permitted device agent/provider adapter is implemented and verified.

## Security rules
- Operate only on networks and devices the operator owns or is explicitly authorized to manage.
- Never commit WiFi passwords, tokens, private keys or other credentials.
- Store secrets in an approved secret manager; configuration files may contain secret references only.
- Provider support must be marked verified only after official documentation review and integration tests.

## Implementation status
Architecture scaffold and catalog/manager baseline. Live provider integrations and hardware execution are not yet verified.
