<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGooglePlayProtectCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_play_protect");
    }
}

function google_google_play_protect_api_manager(): GoogleApiGooglePlayProtectCoreEcosystemManager
{
    return new GoogleApiGooglePlayProtectCoreEcosystemManager();
}
