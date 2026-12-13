<?php
declare(strict_types=1);
require_once dirname(__DIR__) . '/google_provider_storage_ecosystem/manager.php';

/** Read-only STORAGE view of the dedicated Google Provider STORAGE register. */
function google_storage___official_data_status(): array
{
    $status = google_provider_storage_official_data_status();
    $status['domain'] = 'storage';
    $status['domain_label'] = 'STORAGE';
    $status['classification_is_repository_defined'] = true;
    $status['global_google_product_total'] = null;
    $status['live_sync_performed'] = false;
    return $status;
}
