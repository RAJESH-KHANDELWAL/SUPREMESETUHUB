<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleFitCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_fit");
    }
}

function google_google_fit_api_manager(): GoogleApiGoogleFitCoreEcosystemManager
{
    return new GoogleApiGoogleFitCoreEcosystemManager();
}
