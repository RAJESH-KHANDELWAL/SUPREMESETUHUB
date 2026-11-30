<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleYoutubeAdsCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("youtube_ads");
    }
}

function google_youtube_ads_core_manager(): GoogleCoreGoogleYoutubeAdsCoreEcosystemManager
{
    return new GoogleCoreGoogleYoutubeAdsCoreEcosystemManager();
}
