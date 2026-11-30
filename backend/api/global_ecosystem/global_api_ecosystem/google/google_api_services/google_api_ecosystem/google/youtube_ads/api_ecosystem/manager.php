<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleYoutubeAdsCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("youtube_ads");
    }
}

function google_youtube_ads_api_manager(): GoogleApiGoogleYoutubeAdsCoreEcosystemManager
{
    return new GoogleApiGoogleYoutubeAdsCoreEcosystemManager();
}
