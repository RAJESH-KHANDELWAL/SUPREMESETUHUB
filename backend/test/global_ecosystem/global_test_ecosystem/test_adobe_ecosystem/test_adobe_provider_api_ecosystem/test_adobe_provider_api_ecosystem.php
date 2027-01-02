<?php
declare(strict_types=1);

$root = dirname(__DIR__, 6);
$api = $root . '/backend/api/global_ecosystem/global_api_ecosystem/adobe_api_ecosystem';
if (file_exists($api . '/adobe_provider_api_ecosystem')) {
    throw new RuntimeException('Retired Adobe provider API package must be absent.');
}
foreach (['manager.py', 'manager.php'] as $manager) {
    if (!is_file($api . '/' . $manager)) {
        throw new RuntimeException('Missing Adobe API manager: ' . $manager);
    }
}
echo "Adobe provider API retirement checks: PASS\n";
