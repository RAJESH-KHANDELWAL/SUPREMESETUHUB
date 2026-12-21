# Global Hotspot Network Ecosystem

**Canonical path:** \`backend/network/global_ecosystem/global_network_ecosystem/global_hotspot_network_ecosystem/\`

## Purpose
Provide a common, OS-aware runtime interface for Global Hotspot. Shared configuration contracts are portable; native provisioning is delegated to explicit platform providers and is never assumed to work merely because the code runs.

## Implemented
- Validates SSID, country code, interface names, channel, IPv4 subnet, AP address, DHCP pool, and DNS servers.
- Renders hostapd, dnsmasq, and dedicated nftables configuration text for Linux.
- Common adapter selector identifies Linux versus other operating systems.
- Linux adapter performs read-only prerequisite and Wi-Fi AP-mode inspection using fixed-argument \`iw list\`; it does not invoke a shell.
- Linux adapter creates an in-memory deployment plan only. It does not write files, change routes/firewall state, install packages, start services, or request elevation.
- Windows, macOS, and other OSes return an explicit \`native_provider_not_implemented\` report rather than a false success.
- CI runs shared Python/PHP contract checks on Ubuntu 22.04, Ubuntu 24.04, Windows, and macOS.

## Platform support boundary
- **Linux:** Ubuntu, Debian, and Raspberry Pi OS (64-bit) are intended targets for a future privileged provider. Current Linux implementation only inspects dependencies and AP-mode capability and renders a plan. It does not start a live hotspot.
- **Windows and macOS:** shared contracts and adapter-selection tests run on these platforms. Native hotspot provisioning is not implemented.
- **Other systems:** shared contracts remain usable; native provisioning requires a separately reviewed provider.
- A missing tool, unsupported driver, missing AP mode, or unknown capability must be reported explicitly.

## Not yet implemented / verified
- Privileged Linux apply/rollback adapter and systemd lifecycle integration.
- Native Windows and macOS runtime providers.
- Secure atomic config-file writer, service lifecycle, IP forwarding, route management, and firewall integration.
- Hardware/regulatory-domain checks beyond the read-only AP-mode probe.
- DHCP lease/client monitoring, uplink health checks, failover execution, bandwidth accounting, and captive portal.
- End-to-end testing on physical devices across the listed operating systems and adapters.

## Security
Only manage hosts and networks owned by the operator or explicitly authorized. Never commit credentials. Treat the in-memory hostapd plan as sensitive because it contains the Wi-Fi passphrase; do not log or persist it without restrictive permissions. Review generated nftables rules against the host's existing firewall. Never run privileged Wi-Fi/network setup commands on generic GitHub-hosted CI runners.
