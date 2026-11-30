<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleLiveStreamApiCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_live_stream_api");
    }
}

function google_google_live_stream_api_core_manager(): GoogleCoreGoogleLiveStreamApiCoreEcosystemManager
{
    return new GoogleCoreGoogleLiveStreamApiCoreEcosystemManager();
}
