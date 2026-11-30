<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGooglePlayCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_play");
    }
}

function google_google_play_api_manager(): GoogleApiGooglePlayCoreEcosystemManager
{
    return new GoogleApiGooglePlayCoreEcosystemManager();
}
