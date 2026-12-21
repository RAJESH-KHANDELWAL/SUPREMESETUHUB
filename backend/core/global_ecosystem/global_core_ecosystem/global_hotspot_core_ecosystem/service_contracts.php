<?php
declare(strict_types=1);

/** Declarative service inventory only; never executes privileged commands. */
function global_hotspot_linux_service_definitions(): array
{
    return [
        ['service' => 'hostapd', 'package' => 'hostapd', 'purpose' => 'WiFi access-point management', 'required' => true],
        ['service' => 'dnsmasq', 'package' => 'dnsmasq', 'purpose' => 'DHCP and DNS for hotspot clients', 'required' => true],
        ['service' => 'nftables', 'package' => 'nftables', 'purpose' => 'Firewall and network address translation', 'required' => true],
        ['service' => 'systemd', 'package' => 'systemd', 'purpose' => 'Linux service lifecycle supervision', 'required' => true],
    ];
}

/** Validate an explicit failover/balanced uplink plan without changing routes. */
function global_hotspot_validate_uplink_plan(string $mode, string $apInterface, array $uplinks): array
{
    if (!in_array($mode, ['failover', 'balanced'], true)) {
        throw new InvalidArgumentException('mode must be failover or balanced');
    }
    if ($uplinks === []) {
        throw new InvalidArgumentException('at least one uplink must be configured');
    }
    $interfaces = [];
    $priorities = [];
    $enabledCount = 0;
    foreach ($uplinks as $uplink) {
        $interface = $uplink['interface'] ?? null;
        $priority = $uplink['priority'] ?? null;
        $enabled = $uplink['enabled'] ?? true;
        if (!is_string($interface) || !preg_match('/^[A-Za-z0-9_-]+$/', $interface) || $interface === $apInterface) {
            throw new InvalidArgumentException('uplink interface is invalid or conflicts with AP interface');
        }
        if (isset($interfaces[$interface])) {
            throw new InvalidArgumentException('uplink interfaces must be unique');
        }
        if (!is_int($priority) || $priority < 1 || !is_bool($enabled)) {
            throw new InvalidArgumentException('uplink priority or enabled flag is invalid');
        }
        if ($mode === 'failover' && isset($priorities[$priority])) {
            throw new InvalidArgumentException('failover priorities must be unique');
        }
        $interfaces[$interface] = true;
        $priorities[$priority] = true;
        $enabledCount += $enabled ? 1 : 0;
    }
    if ($enabledCount === 0) {
        throw new InvalidArgumentException('at least one uplink must be enabled');
    }
    return ['mode' => $mode, 'uplinks' => $uplinks];
}
