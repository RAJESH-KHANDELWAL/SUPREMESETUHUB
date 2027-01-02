<?php
declare(strict_types=1);

$root = dirname(__DIR__, 6);
$api = require $root . '/backend/api/global_ecosystem/global_api_ecosystem/adobe_api_ecosystem/manager.php';
$status = $api->status();
$families = array_column($status['families'], null, 'folder');
$pdf = $families['adobe_pdf_services_api_ecosystem'];
if ($pdf['base_url_environment_variable'] !== 'ADOBE_PDF_SERVICES_BASE_URL'
    || $status['authentication_configured'] !== false) {
    throw new RuntimeException('Invalid PDF configuration contract');
}
echo "Adobe configuration checks passed.\n";
