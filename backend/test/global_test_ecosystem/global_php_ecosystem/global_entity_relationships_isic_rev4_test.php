<?php
declare(strict_types=1);

require_once __DIR__ . '/../../../../core/global_ecosystem/global_core_ecosystem/global_entity_relationships_core_ecosystem/reference_classifications/isic_rev4/manager.php';
require_once __DIR__ . '/../../../../api/global_ecosystem/global_api_ecosystem/global_entity_relationships_api_ecosystem/reference_classifications/isic_rev4/manager.php';

use GlobalEntityRelationships\CORE\ReferenceClassifications\ISICRev4\Manager as CoreManager;
use GlobalEntityRelationships\API\ReferenceClassifications\ISICRev4\Manager as ApiManager;

$sections = CoreManager::listSections();
if (count($sections) !== 21) {
    throw new RuntimeException('Expected all 21 ISIC Rev.4 broad sections.');
}
if (CoreManager::getSection('a')['code'] !== 'A') {
    throw new RuntimeException('Case-insensitive section lookup failed.');
}
if (CoreManager::getSection('ZZ') !== null) {
    throw new RuntimeException('Unknown section must return null.');
}
if (CoreManager::sourceSummary()['is_universal_entity_taxonomy'] !== false) {
    throw new RuntimeException('ISIC must not be described as a universal entity taxonomy.');
}
if (ApiManager::status()['canonical_owner'] !== 'CORE') {
    throw new RuntimeException('API adapter must identify CORE as canonical owner.');
}
echo "GLOBAL ENTITY RELATIONSHIPS ISIC REV.4: PASS\n";
