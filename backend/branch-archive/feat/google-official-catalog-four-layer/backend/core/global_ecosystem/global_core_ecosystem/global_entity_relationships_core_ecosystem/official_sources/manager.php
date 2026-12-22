<?php
/** Read-only official-source registry manager. */
final class OfficialSourceRegistryManager
{
    private array $records;

    public function __construct(?string $catalogPath = null)
    {
        $path = $catalogPath ?? __DIR__ . '/catalog.json';
        $raw = is_file($path) ? file_get_contents($path) : false;
        $decoded = $raw === false ? null : json_decode($raw, true);
        $this->records = is_array($decoded['records'] ?? null) ? $decoded['records'] : [];
    }

    public function status(): array
    {
        return [
            'success' => true,
            'source_count' => count($this->records),
            'live_connections_verified' => 0,
            'coverage_status' => 'CURATED_NON_EXHAUSTIVE_REFERENCE_CATALOG',
        ];
    }

    public function listSources(?string $jurisdiction = null, ?string $authorityType = null): array
    {
        $items = array_values(array_filter($this->records, static function (array $item) use ($jurisdiction, $authorityType): bool {
            return ($jurisdiction === null || strtoupper($jurisdiction) === ($item['jurisdiction'] ?? ''))
                && ($authorityType === null || strtoupper($authorityType) === ($item['authority_type'] ?? ''));
        }));
        return ['success' => true, 'count' => count($items), 'records' => $items];
    }
}
