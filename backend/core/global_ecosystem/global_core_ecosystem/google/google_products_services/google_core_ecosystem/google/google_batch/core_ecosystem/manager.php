<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleBatchCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_batch");
    }
}

function google_google_batch_core_manager(): GoogleCoreGoogleBatchCoreEcosystemManager
{
    return new GoogleCoreGoogleBatchCoreEcosystemManager();
}
