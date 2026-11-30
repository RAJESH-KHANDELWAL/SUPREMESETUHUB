<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleDataformCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_dataform");
    }
}

function google_google_dataform_api_manager(): GoogleApiGoogleDataformCoreEcosystemManager
{
    return new GoogleApiGoogleDataformCoreEcosystemManager();
}
