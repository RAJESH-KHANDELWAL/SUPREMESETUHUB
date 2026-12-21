# Global Hotspot Network Ecosystem

**Canonical path:** `backend/network/global_ecosystem/global_network_ecosystem/global_hotspot_network_ecosystem/`

## Purpose
Provide portable hotspot configuration validation/rendering and a platform-adapter boundary. The shared configuration layer must not assume one operating system; platform-specific runtime providers are selected only when their OS, privileges, drivers, and Wi-Fi hardware support the requested operation.

## Implemented
- Validates SSID, country code, interface names, channel, IPv4 subnet, AP address, DHCP pool, and DNS servers.
- Renders hostapd, dnsmasq, and dedicated nftables configuration text for Linux.
- Accepts the WPA2 passphrase only as a runtime argument; never store real credentials in source control or logs.
- Rendering is deterministic and side-effect-free: no commands, file writes, firewall changes, route changes, package installation, or service starts.
- CI runs the shared Python/PHP contract checks on Ubuntu 22.04, Ubuntu 24.04, Windows, and macOS.

## Platform support boundary
- **Linux runtime target:** Ubuntu, Debian, and Raspberry Pi OS (64-bit) are intended Linux targets for the hostapd/dnsmasq/nftables adapter. Actual support must be verified against the distribution version, kernel, Wi-Fi driver, regulatory domain, and adapter AP-mode capability.
- **Windows and macOS:** shared configuration and contract tests run on these platforms. Native hotspot provisioning is not implemented by the current Linux renderer; these CI runs do not claim that hostapd, dnsmasq, or nftables can run there.
- **Other Linux distributions/devices:** use the common contracts only until a compatible runtime provider and hardware validation are added.
- A device without AP mode, a compatible driver, or required privileges must return an explicit unsupported-capability result rather than pretending hotspot startup succeeded.

## Not yet implemented / verified
- Privileged Linux apply/rollback adapter and systemd lifecycle integration.
- Native Windows and macOS runtime providers.
- Hardware capability checks, regulatory-domain verification, and radio concurrency validation.
- DHCP lease/client monitoring, uplink health checks, failover execution, bandwidth accounting, and captive portal.
- End-to-end testing on physical devices across the listed Linux distributions.

## Security
Only manage hosts and networks owned by the operator or explicitly authorized. Review generated nftables rules against the host's existing firewall before any deployment. Keep secrets in a secret manager and rendered configuration files permission-restricted. Never run privileged Wi-Fi/network setup commands on generic GitHub-hosted CI runners.
