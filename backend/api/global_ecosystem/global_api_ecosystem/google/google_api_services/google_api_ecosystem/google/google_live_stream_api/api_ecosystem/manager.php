<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleLiveStreamApiCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_live_stream_api");
    }
}

function google_google_live_stream_api_api_manager(): GoogleApiGoogleLiveStreamApiCoreEcosystemManager
{
    return new GoogleApiGoogleLiveStreamApiCoreEcosystemManager();
}
