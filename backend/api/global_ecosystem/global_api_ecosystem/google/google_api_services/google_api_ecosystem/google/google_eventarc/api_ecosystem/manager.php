<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleEventarcCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_eventarc");
    }
}

function google_google_eventarc_api_manager(): GoogleApiGoogleEventarcCoreEcosystemManager
{
    return new GoogleApiGoogleEventarcCoreEcosystemManager();
}
