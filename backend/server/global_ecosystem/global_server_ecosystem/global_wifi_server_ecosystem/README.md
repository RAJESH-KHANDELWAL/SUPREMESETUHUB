# Global WiFi Server Ecosystem

**Canonical path:** `backend/server/global_ecosystem/global_server_ecosystem/global_wifi_server_ecosystem/`

## Purpose
Server-side WiFi management services and authorized device-agent coordination.

## Operating and security boundary
- Operate only on networks, devices and routers owned by the operator or explicitly authorized for management.
- Never discover, expose or extract third-party WiFi passwords.
- Never commit passwords, tokens, private keys or recovery codes. Use a managed secret store and references only.
- Require explicit authorization before any action that changes network configuration.
- This package is an architecture foundation, not a live hardware/router/cloud integration.

## Status
Architecture scaffold. Provider integrations and runtime operations remain unverified until official documentation, authorized credentials and automated integration tests are available.
