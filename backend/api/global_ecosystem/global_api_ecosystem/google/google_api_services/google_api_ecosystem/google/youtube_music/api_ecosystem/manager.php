<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleYoutubeMusicCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("youtube_music");
    }
}

function google_youtube_music_api_manager(): GoogleApiGoogleYoutubeMusicCoreEcosystemManager
{
    return new GoogleApiGoogleYoutubeMusicCoreEcosystemManager();
}
