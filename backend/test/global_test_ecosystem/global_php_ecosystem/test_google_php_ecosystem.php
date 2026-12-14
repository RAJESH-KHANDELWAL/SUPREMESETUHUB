<?php
declare(strict_types=1);

require_once dirname(__DIR__, 3) . '/php/global_ecosystem/global_php_ecosystem/google_php_ecosystem/bootstrap.php';

use SupremeSetuHub\GlobalEcosystem\PHP\Google\GooglePhpEcosystemManager;

$manager = new GooglePhpEcosystemManager();
$health = $manager->health();
if ($health['healthy'] !== true || $health['live_google_connection_verified'] !== false) {
    throw new RuntimeException('Google PHP ecosystem health contract failed.');
}
$inventory = $manager->inventory();
if ($inventory['language'] !== 'php' || !array_key_exists('google/apiclient', $inventory['packages'])) {
    throw new RuntimeException('Google PHP SDK inventory contract failed.');
}
echo "Google PHP ecosystem tests passed.\n";
