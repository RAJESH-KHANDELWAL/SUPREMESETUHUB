<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleTvStreamerCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_tv_streamer");
    }
}

function google_google_tv_streamer_api_manager(): GoogleApiGoogleTvStreamerCoreEcosystemManager
{
    return new GoogleApiGoogleTvStreamerCoreEcosystemManager();
}
