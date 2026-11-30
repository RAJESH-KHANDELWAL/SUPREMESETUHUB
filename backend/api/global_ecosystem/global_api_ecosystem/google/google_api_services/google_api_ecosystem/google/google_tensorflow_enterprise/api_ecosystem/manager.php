<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleTensorflowEnterpriseCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_tensorflow_enterprise");
    }
}

function google_google_tensorflow_enterprise_api_manager(): GoogleApiGoogleTensorflowEnterpriseCoreEcosystemManager
{
    return new GoogleApiGoogleTensorflowEnterpriseCoreEcosystemManager();
}
