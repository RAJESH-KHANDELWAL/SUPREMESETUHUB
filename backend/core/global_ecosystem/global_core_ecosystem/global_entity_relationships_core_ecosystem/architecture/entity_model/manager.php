<?php
declare(strict_types=1);

/** Read-only compatibility facade over the canonical CORE entity-class taxonomy. */
final class EntityModelManager
{
    private static function document(): array
    {
        $path = dirname(__DIR__, 2) . '/taxonomy/entity_classes/catalog.json';
        $raw = file_get_contents($path);
        if ($raw === false) {
            throw new RuntimeException('Unable to read canonical entity-class catalog: ' . $path);
        }
        $document = json_decode($raw, true, 512, JSON_THROW_ON_ERROR);
        if (!is_array($document['records'] ?? null)) {
            throw new RuntimeException('Canonical entity-class catalog must contain a records array');
        }
        return $document;
    }

    public static function catalog(): array
    {
        $document = self::document();
        $records = $document['records'];
        foreach ($records as &$record) {
            $record['entity_type'] = $record['id'];
            $record['definition'] = $record['proposed_definition'] ?? '';
        }
        unset($record);
        return $records;
    }

    public static function status(): array
    {
        $document = self::document();
        return [
            'success' => true,
            'component' => 'entity_model',
            'catalog_id' => $document['catalog_id'] ?? null,
            'catalog_version' => $document['version'] ?? null,
            'catalog_status' => $document['status'] ?? null,
            'entity_type_count' => count($document['records']),
            'read_only' => true,
            'production_ready' => false,
        ];
    }
}
