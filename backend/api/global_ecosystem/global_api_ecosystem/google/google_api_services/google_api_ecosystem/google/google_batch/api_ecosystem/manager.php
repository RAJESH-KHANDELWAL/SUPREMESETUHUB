<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleBatchCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_batch");
    }
}

function google_google_batch_api_manager(): GoogleApiGoogleBatchCoreEcosystemManager
{
    return new GoogleApiGoogleBatchCoreEcosystemManager();
}
