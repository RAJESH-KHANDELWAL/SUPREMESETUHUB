# Global WiFi Test Ecosystem

**Canonical path:** `backend/test/global_ecosystem/global_test_ecosystem/global_wifi_test_ecosystem/`

## Purpose
Automated contract, security, provider-mock, integration and regression testing.

## Operating and security boundary
- Operate only on networks, devices and routers owned by the operator or explicitly authorized for management.
- Never discover, expose or extract third-party WiFi passwords.
- Never commit passwords, tokens, private keys or recovery codes. Use a managed secret store and references only.
- Require explicit authorization before any action that changes network configuration.
- This package is an architecture foundation, not a live hardware/router/cloud integration.

## Status
Architecture scaffold. Provider integrations and runtime operations remain unverified until official documentation, authorized credentials and automated integration tests are available.
