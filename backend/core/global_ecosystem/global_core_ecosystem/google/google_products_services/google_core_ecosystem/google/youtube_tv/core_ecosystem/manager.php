<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleYoutubeTvCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("youtube_tv");
    }
}

function google_youtube_tv_core_manager(): GoogleCoreGoogleYoutubeTvCoreEcosystemManager
{
    return new GoogleCoreGoogleYoutubeTvCoreEcosystemManager();
}
