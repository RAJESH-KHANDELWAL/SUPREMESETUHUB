# Global Hotspot Core Ecosystem

**Canonical path:** `backend/core/global_ecosystem/global_core_ecosystem/global_hotspot_core_ecosystem/`

## Purpose
Owns the core domain contracts, lifecycle coordination, capability registry, policy boundaries, and orchestration interfaces for the Global Hotspot system. This ecosystem belongs inside **Global Core Ecosystem**, alongside the Global WiFi Core Ecosystem.

## Responsibilities
- `control/` — authorized hotspot control operations.
- `coordination/` — coordination between hotspot subsystems.
- `contracts/` — stable interfaces and data contracts.
- `registry/` — module and provider registration.
- `lifecycle/` — initialize, start, stop, restart, and shutdown contracts.
- `governance/` — configuration validation, permissions, and operational policy.
- `service_interfaces/` — interfaces for AP, DHCP/DNS, uplink, firewall, client, and monitoring services.

## Runtime boundary
The core defines contracts and orchestration boundaries. Hardware/network actions must be performed only by explicit Linux adapters with required privileges. Merely importing this package must not change network configuration, firewall rules, or wireless state.

## Security rules
- Manage only networks and devices the operator owns or is authorized to administer.
- Never commit passwords, tokens, private keys, or other credentials.
- Validate configuration before any privileged operation.
- Never silently overwrite existing host network or firewall configuration.

## Implementation status
Architecture scaffold and catalog/manager baseline. Live Linux hotspot operation, hardware integration, and production deployment are not yet verified.
