<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleTensorflowCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("tensorflow");
    }
}

function google_tensorflow_api_manager(): GoogleApiGoogleTensorflowCoreEcosystemManager
{
    return new GoogleApiGoogleTensorflowCoreEcosystemManager();
}
