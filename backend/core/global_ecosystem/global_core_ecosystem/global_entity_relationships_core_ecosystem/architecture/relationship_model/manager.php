<?php
declare(strict_types=1);

/** Read-only compatibility facade over the canonical CORE relationship-predicate taxonomy. */
final class RelationshipModelManager
{
    private static function document(): array
    {
        $path = dirname(__DIR__, 2) . '/taxonomy/relationship_predicates/catalog.json';
        $raw = file_get_contents($path);
        if ($raw === false) {
            throw new RuntimeException('Unable to read canonical relationship-predicate catalog: ' . $path);
        }
        $document = json_decode($raw, true, 512, JSON_THROW_ON_ERROR);
        if (!is_array($document['records'] ?? null)) {
            throw new RuntimeException('Canonical relationship-predicate catalog must contain a records array');
        }
        return $document;
    }

    public static function catalog(): array
    {
        $document = self::document();
        $records = $document['records'];
        foreach ($records as &$record) {
            $record['predicate'] = $record['id'];
            $record['inverse'] = $record['inverse_predicate_id'] ?? null;
            $record['directed'] = ($record['directionality'] ?? null) === 'DIRECTED';
        }
        unset($record);
        return $records;
    }

    public static function status(): array
    {
        $document = self::document();
        return [
            'success' => true,
            'component' => 'relationship_model',
            'catalog_id' => $document['catalog_id'] ?? null,
            'catalog_version' => $document['version'] ?? null,
            'catalog_status' => $document['status'] ?? null,
            'relationship_predicate_count' => count($document['records']),
            'inverse_integrity' => 'VALIDATED_BY_CANONICAL_TAXONOMY_TESTS',
            'read_only' => true,
            'production_ready' => false,
        ];
    }
}
