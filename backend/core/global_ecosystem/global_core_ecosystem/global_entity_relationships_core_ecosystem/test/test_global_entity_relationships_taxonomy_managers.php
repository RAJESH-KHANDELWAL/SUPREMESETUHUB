<?php
declare(strict_types=1);

require_once __DIR__ . '/../architecture/entity_model/manager.php';
require_once __DIR__ . '/../architecture/relationship_model/manager.php';

$entities = EntityModelManager::catalog();
$predicates = RelationshipModelManager::catalog();
$entityStatus = EntityModelManager::status();
$relationshipStatus = RelationshipModelManager::status();

if (count($entities) !== 279 || $entityStatus['entity_type_count'] !== 279) {
    throw new RuntimeException('Entity taxonomy manager does not expose all 279 canonical draft classes.');
}
if (count($predicates) !== 177 || $relationshipStatus['relationship_predicate_count'] !== 177) {
    throw new RuntimeException('Relationship taxonomy manager does not expose all 177 canonical draft predicates.');
}

$byId = [];
foreach ($predicates as $predicate) {
    if (isset($byId[$predicate['id']])) {
        throw new RuntimeException('Duplicate relationship predicate ID: ' . $predicate['id']);
    }
    $byId[$predicate['id']] = $predicate;
}
foreach ($predicates as $predicate) {
    $inverse = $predicate['inverse_predicate_id'] ?? null;
    if ($inverse === null) {
        if (($predicate['inverse_mapping_status'] ?? null) !== 'UNRESOLVED_REQUIRES_SEMANTIC_REVIEW') {
            throw new RuntimeException('Unmapped inverse must carry an explicit review status: ' . $predicate['id']);
        }
        continue;
    }
    if (!isset($byId[$inverse])) {
        throw new RuntimeException('Missing inverse predicate for: ' . $predicate['id']);
    }
    if (($byId[$inverse]['inverse_predicate_id'] ?? null) !== $predicate['id']) {
        throw new RuntimeException('Non-reciprocal inverse predicate for: ' . $predicate['id']);
    }
}

if (!$entityStatus['read_only'] || !$relationshipStatus['read_only']) {
    throw new RuntimeException('Taxonomy managers must remain read-only.');
}
if ($entityStatus['production_ready'] || $relationshipStatus['production_ready']) {
    throw new RuntimeException('Taxonomy managers must not claim production readiness.');
}
require_once __DIR__ . '/../standards/manager.php';
$standardsDocument = \GlobalEntityRelationships\Core\Standards\Manager::catalog();
$standardsStatus = \GlobalEntityRelationships\Core\Standards\Manager::status();
if (count($standardsDocument['standards'] ?? []) !== 14 || $standardsStatus['standard_count'] !== 14) {
    throw new RuntimeException('CORE standards catalog must expose all fourteen curated standards and design references.');
}
require_once __DIR__ . '/../architecture/standards/manager.php';
$legacyStandards = StandardsManager::catalog();
if (count($legacyStandards) !== 14 || StandardsManager::status()['standard_reference_count'] !== 14) {
    throw new RuntimeException('Legacy CORE standards manager must delegate to the nine-record canonical catalog.');
}
$apiRoot = dirname(__DIR__, 5) . '/api/global_ecosystem/global_api_ecosystem/global_entity_relationships_api_ecosystem';
require_once $apiRoot . '/standards/manager.php';
$apiStandardsDocument = \\GlobalEntityRelationships\\API\\Standards\\Manager::catalog();
$apiStandardsStatus = \\GlobalEntityRelationships\\API\\Standards\\Manager::status();
if (count($apiStandardsDocument['standards'] ?? []) !== 14
    || $apiStandardsStatus['standard_count'] !== 14
    || $apiStandardsStatus['source_of_truth'] !== 'CORE') {
    throw new RuntimeException('API standards adapter must delegate to the fourteen-record CORE catalog.');
}
require_once __DIR__ . '/../quality/manager.php';
$qualityDocument = \GlobalEntityRelationships\Core\Quality\Manager::catalog();
$qualityStatus = \GlobalEntityRelationships\Core\Quality\Manager::status();
if (count($qualityDocument['findings'] ?? []) !== 5
    || $qualityStatus['finding_count'] !== 5
    || $qualityStatus['open_finding_count'] !== 5) {
    throw new RuntimeException('CORE taxonomy quality manager must expose all five open review findings.');
}

echo "CORE taxonomy managers: 279 entity classes, 177 predicates, reciprocal inverse integrity passed.\n";
