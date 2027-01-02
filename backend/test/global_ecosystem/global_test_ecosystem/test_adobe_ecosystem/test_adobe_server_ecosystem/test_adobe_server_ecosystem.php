<?php
declare(strict_types=1);

$root = dirname(__DIR__, 6);
$api = require $root . '/backend/api/global_ecosystem/global_api_ecosystem/adobe_api_ecosystem/manager.php';
$status = $api->status();
$families = array_column($status['families'], null, 'folder');
$routes = $families['adobe_pdf_services_api_ecosystem']['endpoint_catalog'];
if (!array_filter($routes, fn($r) => ($r['method'] ?? '') === 'POST' && ($r['path'] ?? '') === '/assets')) {
    throw new RuntimeException('Missing PDF asset upload route');
}
echo "Adobe server checks passed.\n";
