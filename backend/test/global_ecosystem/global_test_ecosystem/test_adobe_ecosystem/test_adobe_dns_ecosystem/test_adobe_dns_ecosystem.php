<?php
declare(strict_types=1);

$root = dirname(__DIR__, 6);
$api = require $root . '/backend/api/global_ecosystem/global_api_ecosystem/adobe_api_ecosystem/manager.php';
$status = $api->status();
$families = array_column($status['families'], null, 'folder');
$hosts = [];
foreach ($families['adobe_pdf_services_api_ecosystem']['endpoint_catalog'] as $entry) {
    $hosts[] = parse_url($entry['base_url'] ?? '', PHP_URL_HOST);
}
if (!in_array('pdf-services.adobe.io', $hosts, true)) {
    throw new RuntimeException('PDF Services host missing');
}
echo "Adobe dns checks passed.\n";
