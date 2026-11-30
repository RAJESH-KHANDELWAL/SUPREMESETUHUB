<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleFitbitCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("fitbit");
    }
}

function google_fitbit_api_manager(): GoogleApiGoogleFitbitCoreEcosystemManager
{
    return new GoogleApiGoogleFitbitCoreEcosystemManager();
}
