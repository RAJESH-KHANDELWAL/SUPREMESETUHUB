<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleHomeCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_home");
    }
}

function google_google_home_api_manager(): GoogleApiGoogleHomeCoreEcosystemManager
{
    return new GoogleApiGoogleHomeCoreEcosystemManager();
}
