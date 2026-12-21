<?php
declare(strict_types=1);

/** Side-effect-free core contracts; no host network changes are performed. */
function global_hotspot_core_ecosystem_catalog(): array
{
    return [
        'ecosystem_id' => 'core.global_hotspot',
        'name' => 'Global Hotspot Core Ecosystem',
        'path' => 'backend/core/global_ecosystem/global_core_ecosystem/global_hotspot_core_ecosystem',
        'status' => 'architecture_scaffold',
        'live_integration_verified' => false,
        'capabilities' => ['control', 'coordination', 'contracts', 'registry', 'lifecycle', 'governance', 'service_interfaces'],
    ];
}

function global_hotspot_core_validate_config(array $config): array
{
    $ssid = $config['ssid'] ?? null;
    $country = $config['country_code'] ?? null;
    $interface = $config['wireless_interface'] ?? null;
    $security = $config['security'] ?? 'wpa2-wpa3';
    $uplinks = $config['uplink_interfaces'] ?? [];
    $maxClients = $config['max_clients'] ?? 64;
    if (!is_string($ssid) || strlen($ssid) < 1 || strlen($ssid) > 32 || preg_match('/[\\x00-\\x1F\\x7F]/', $ssid)) {
        throw new InvalidArgumentException('SSID must contain 1 to 32 bytes and no control characters');
    }
    if (!is_string($country) || !preg_match('/^[A-Z]{2}$/', $country)) {
        throw new InvalidArgumentException('country_code must be a two-letter uppercase ISO code');
    }
    if (!is_string($interface) || !preg_match('/^[A-Za-z0-9_-]+$/', $interface)) {
        throw new InvalidArgumentException('wireless_interface must be a valid interface identifier');
    }
    if (!in_array($security, ['wpa2', 'wpa2-wpa3', 'wpa3'], true)) {
        throw new InvalidArgumentException('unsupported wireless security mode');
    }
    if (!is_int($maxClients) || $maxClients < 1 || $maxClients > 4096) {
        throw new InvalidArgumentException('max_clients must be an integer from 1 to 4096');
    }
    if (!is_array($uplinks) || count($uplinks) !== count(array_unique($uplinks))) {
        throw new InvalidArgumentException('uplink_interfaces must be a unique array');
    }
    foreach ($uplinks as $uplink) {
        if (!is_string($uplink) || !preg_match('/^[A-Za-z0-9_-]+$/', $uplink) || $uplink === $interface) {
            throw new InvalidArgumentException('each uplink must be valid and distinct from the AP interface');
        }
    }
    if (in_array($interface, $uplinks, true)) {
        throw new InvalidArgumentException('wireless AP interface cannot also be an uplink');
    }
    return $config;
}

function global_hotspot_core_transition(string $current, string $target): string
{
    $allowed = [
        'stopped' => ['starting'],
        'starting' => ['running', 'failed', 'stopping'],
        'running' => ['stopping', 'failed'],
        'stopping' => ['stopped', 'failed'],
        'failed' => ['stopping', 'stopped'],
    ];
    if (!isset($allowed[$current]) || !in_array($target, $allowed[$current], true)) {
        throw new InvalidArgumentException("invalid hotspot lifecycle transition: {$current} -> {$target}");
    }
    return $target;
}
