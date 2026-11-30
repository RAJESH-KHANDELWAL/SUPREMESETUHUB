<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleApigeeCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_apigee");
    }
}

function google_google_apigee_api_manager(): GoogleApiGoogleApigeeCoreEcosystemManager
{
    return new GoogleApiGoogleApigeeCoreEcosystemManager();
}
