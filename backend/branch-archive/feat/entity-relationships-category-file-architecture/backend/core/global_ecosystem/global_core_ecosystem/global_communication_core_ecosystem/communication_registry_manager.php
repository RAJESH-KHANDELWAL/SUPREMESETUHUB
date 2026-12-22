<?php
declare(strict_types=1);
/** Read-only communication CORE registry facade. */
function communication_core_registry(string $file): array {
    $allowed = ['provider_directory_registry.json', 'communication_domain_registry.json'];
    if (!in_array($file, $allowed, true)) throw new InvalidArgumentException('Unknown registry');
    return json_decode((string) file_get_contents(__DIR__ . DIRECTORY_SEPARATOR . $file), true, 512, JSON_THROW_ON_ERROR);
}
function communication_core_list_providers(?string $family = null, ?string $region = null): array {
    $rows = communication_core_registry('provider_directory_registry.json')['providers'];
    return array_values(array_filter($rows, static fn($r) => ($family === null || $r['family'] === $family) && ($region === null || $r['region'] === $region)));
}
function communication_core_get_provider(string $id): ?array {
    foreach (communication_core_list_providers() as $row) if ($row['id'] === $id) return $row;
    return null;
}
function communication_core_list_domains(): array { return communication_core_registry('communication_domain_registry.json')['domains']; }
