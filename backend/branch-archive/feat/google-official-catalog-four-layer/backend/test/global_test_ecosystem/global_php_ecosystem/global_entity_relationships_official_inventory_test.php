<?php
declare(strict_types=1);

require_once __DIR__ . '/../../../core/global_ecosystem/global_core_ecosystem/global_entity_relationships_core_ecosystem/official_global_inventory/manager.php';
require_once __DIR__ . '/../../../api/global_ecosystem/global_api_ecosystem/global_entity_relationships_api_ecosystem/official_global_inventory/manager.php';

use GlobalEntityRelationships\CORE\OfficialGlobalInventory\Manager as CoreManager;
use GlobalEntityRelationships\API\OfficialGlobalInventory\Manager as ApiManager;

$sources = CoreManager::listSources();
if (count($sources) !== 11) { throw new RuntimeException('Expected 11 initial source records.'); }
if (CoreManager::getSource('gleif-lei')['id'] !== 'GLEIF-LEI') { throw new RuntimeException('Source lookup failed.'); }
if (count(CoreManager::listSources('geography')) !== 2) { throw new RuntimeException('Domain filter failed.'); }
if (ApiManager::status()['canonical_owner'] !== 'CORE') { throw new RuntimeException('API must delegate canonical ownership to CORE.'); }
echo "GLOBAL ENTITY RELATIONSHIPS OFFICIAL INVENTORY: PASS\n";
