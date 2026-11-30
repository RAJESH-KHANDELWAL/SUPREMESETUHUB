<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleYoutubeKidsCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("youtube_kids");
    }
}

function google_youtube_kids_core_manager(): GoogleCoreGoogleYoutubeKidsCoreEcosystemManager
{
    return new GoogleCoreGoogleYoutubeKidsCoreEcosystemManager();
}
