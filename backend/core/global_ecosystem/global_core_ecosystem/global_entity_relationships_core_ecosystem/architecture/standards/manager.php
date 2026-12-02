<?php
declare(strict_types=1);

/** Compatibility facade over the canonical CORE standards catalog. */
final class StandardsManager
{
    private static function document(): array
    {
        $path = dirname(__DIR__, 2) . '/standards/catalog.json';
        $raw = file_get_contents($path);
        if ($raw === false) {
            throw new RuntimeException('Unable to read canonical CORE standards catalog: ' . $path);
        }
        $document = json_decode($raw, true, 512, JSON_THROW_ON_ERROR);
        if (!is_array($document['standards'] ?? null)) {
            throw new RuntimeException('Canonical standards catalog must contain a standards array');
        }
        return $document;
    }

    public static function catalog(): array
    {
        $document = self::document();
        $records = $document['standards'];
        foreach ($records as &$record) {
            $record['standard_id'] = $record['id'];
            $record['scope'] = $record['scope'] ?? '';
            $record['status_note'] = $record['limitations'] ?? '';
        }
        unset($record);
        return $records;
    }

    public static function status(): array
    {
        $document = self::document();
        return [
            'success' => true,
            'component' => 'standards',
            'standard_reference_count' => count($document['standards']),
            'catalog_status' => $document['status'] ?? null,
            'read_only' => true,
            'production_ready' => false,
        ];
    }
}
