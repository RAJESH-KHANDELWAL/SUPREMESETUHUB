<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleYoutubeTvCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("youtube_tv");
    }
}

function google_youtube_tv_api_manager(): GoogleApiGoogleYoutubeTvCoreEcosystemManager
{
    return new GoogleApiGoogleYoutubeTvCoreEcosystemManager();
}
