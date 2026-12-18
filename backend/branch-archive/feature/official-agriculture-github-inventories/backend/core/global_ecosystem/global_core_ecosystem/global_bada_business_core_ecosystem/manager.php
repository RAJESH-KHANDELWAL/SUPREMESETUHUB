<?php
declare(strict_types=1);

/** CORE read-only manager for the shared Bada Business link registry. */
function bada_business_core_registry_path(): string {
    return dirname(__DIR__, 4) . '/global_ecosystem/global_bada_business_ecosystem/links/bada_business_link_registry.json';
}

function bada_business_core_get_link_catalog(): array {
    $path = bada_business_core_registry_path();
    if (!is_file($path)) {
        throw new RuntimeException('Bada Business link registry JSON not found: ' . $path);
    }
    $raw = file_get_contents($path);
    if ($raw === false) {
        throw new RuntimeException('Unable to read Bada Business link registry.');
    }
    $data = json_decode($raw, true, 512, JSON_THROW_ON_ERROR);
    $links = [];
    foreach (($data['groups'] ?? []) as $group) {
        foreach (($group['links'] ?? []) as $link) {
            $links[] = $link;
        }
    }
    return [
        'success' => true,
        'ecosystem_id' => 'GLOBAL_BADA_BUSINESS_CORE_ECOSYSTEM',
        'source_registry' => $data['ecosystem_id'] ?? null,
        'status' => $data['status'] ?? 'UNKNOWN',
        'provider' => $data['provider'] ?? 'Bada Business',
        'group_count' => count($data['groups'] ?? []),
        'link_count' => count($links),
        'groups' => $data['groups'] ?? [],
        'links' => $links,
        'verification_policy' => $data['verification_policy'] ?? null,
    ];
}

function bada_business_core_get_link(string $linkId): ?array {
    foreach (bada_business_core_get_link_catalog()['links'] as $link) {
        if (($link['id'] ?? null) === trim(strtolower($linkId))) {
            return $link;
        }
    }
    return null;
}
