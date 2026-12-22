<?php
/** Read-only manager for the Entity Relationships API data package. */
declare(strict_types=1);

function global_entity_relationships_api_data_status(): array
{
    $root = __DIR__;
    $registries = [
        'entity_relationships.json',
        'official_interoperability_standards_registry.json',
        'api_capability_registry.json',
    ];
    $status = [];
    foreach ($registries as $name) {
        $status[$name] = is_file($root . DIRECTORY_SEPARATOR . $name);
    }
    return [
        'package' => 'GLOBAL-ENTITY-RELATIONSHIPS-API-DATA',
        'mode' => 'LOCAL_READ_ONLY',
        'registries' => $status,
    ];
}
