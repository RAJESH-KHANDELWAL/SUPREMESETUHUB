<?php
declare(strict_types=1);
/** Read-only communication API evidence registry facade. */
function communication_api_registry(): array {
    return json_decode((string) file_get_contents(__DIR__ . '/official_api_registry.json'), true, 512, JSON_THROW_ON_ERROR);
}
function communication_api_list_provider_evidence(?string $status = null): array {
    $rows = communication_api_registry()['providers'];
    if ($status === null) return $rows;
    return array_values(array_filter($rows, static fn($r) => $r['documentation_status'] === $status));
}
function communication_api_get_provider_evidence(string $id): ?array {
    foreach (communication_api_registry()['providers'] as $row) if ($row['provider_id'] === $id) return $row;
    return null;
}
