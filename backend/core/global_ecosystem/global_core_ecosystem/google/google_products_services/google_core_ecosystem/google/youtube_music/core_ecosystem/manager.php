<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleYoutubeMusicCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("youtube_music");
    }
}

function google_youtube_music_core_manager(): GoogleCoreGoogleYoutubeMusicCoreEcosystemManager
{
    return new GoogleCoreGoogleYoutubeMusicCoreEcosystemManager();
}
