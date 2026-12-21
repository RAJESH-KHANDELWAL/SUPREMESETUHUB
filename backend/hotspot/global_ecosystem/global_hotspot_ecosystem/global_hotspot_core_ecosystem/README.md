# Global Hotspot Core Ecosystem

## Purpose
The Global Hotspot Core Ecosystem is the central runtime foundation for the Backend Global Hotspot Ecosystem. It coordinates hotspot services without combining the separate Backend WiFi Ecosystem or Backend Global WiFi Ecosystem.

## Core responsibilities
- **Lifecycle management:** initialize, start, stop, restart, and report hotspot service state.
- **Configuration management:** validate Linux host, wireless interface, SSID, security mode, uplink, DHCP/DNS, and network settings.
- **Service orchestration:** coordinate access-point, DHCP/DNS, routing/NAT, firewall, and monitoring adapters.
- **Network-source selection:** support both WiFi and Ethernet/LAN internet uplinks, with explicit priority and failover policy.
- **Client coordination:** provide a common interface for connected-device discovery and session services.
- **Health and events:** expose readiness, health checks, structured events, and operational errors.
- **Safety controls:** validate configuration before applying it; never silently replace host firewall or network settings.

## Core modules
| Module | Responsibility |
|---|---|
| `core_manager` | Core lifecycle and orchestration |
| `config_manager` | Configuration loading and validation |
| `interface_manager` | Wireless and uplink interface discovery |
| `uplink_manager` | WiFi/Ethernet source selection and failover |
| `service_registry` | Register and coordinate hotspot services |
| `health_manager` | Readiness, health, and diagnostics |
| `event_manager` | Structured events and audit trail |
| `security_policy` | Safe configuration and operation boundaries |

## Runtime dependencies
The core is designed to integrate with Linux networking components such as NetworkManager or hostapd, dnsmasq, iproute2, and nftables through replaceable adapters. The core must not assume that these packages or privileges are present; it must detect and report missing prerequisites.

## Interfaces
- Internal Python service interfaces for orchestration.
- Backend API integration for status and controlled operations.
- Persistent configuration and event storage through separately managed storage components.
- Dashboard integration through read-only health and status endpoints unless an authorized control action is explicitly requested.

## Initial acceptance criteria
1. Runs on a supported Linux host and reports missing system prerequisites clearly.
2. Detects available wireless interfaces and WiFi/Ethernet uplinks.
3. Validates configuration without applying network changes.
4. Reports core lifecycle and dependency health.
5. Supports safe start/stop orchestration through explicit privileged adapters.
6. Includes unit and integration tests before production deployment.

## Scope boundary
This directory defines the core architecture. It does not by itself provide a production-ready hotspot, live WiFi broadcast, authentication portal, database, API server, or dashboard. Those are separate implementation components and require Linux hardware and deployment testing.

## Related ecosystem
Parent: `backend/hotspot/global_ecosystem/global_hotspot_ecosystem/`
