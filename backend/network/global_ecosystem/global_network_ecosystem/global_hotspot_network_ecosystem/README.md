# Global Hotspot Network Ecosystem

**Canonical path:** `backend/network/global_ecosystem/global_network_ecosystem/global_hotspot_network_ecosystem/`

## Purpose
Render validated Linux WiFi access-point, DHCP/DNS, and NAT configuration for an explicitly authorized host.

## Implemented
- Validates SSID, country code, interface names, channel, IPv4 subnet, AP address, DHCP pool, and DNS servers.
- Renders hostapd, dnsmasq, and dedicated nftables configuration text.
- Accepts the WPA2 passphrase only as a runtime argument; never store real credentials in source control or logs.
- Rendering is deterministic and side-effect-free: no commands, file writes, firewall changes, route changes, package installation, or service starts.

## Not yet implemented / verified
- Privileged Linux apply/rollback adapter and systemd lifecycle integration.
- Hardware capability checks, regulatory-domain verification, and radio concurrency validation.
- DHCP lease/client monitoring, uplink health checks, failover execution, bandwidth accounting, and captive portal.
- End-to-end testing on the target Linux distribution and WiFi adapter.

## Security
Only manage hosts and networks owned by the operator or explicitly authorized. Review generated nftables rules against the host's existing firewall before any deployment. Keep secrets in a secret manager and rendered configuration files permission-restricted.
