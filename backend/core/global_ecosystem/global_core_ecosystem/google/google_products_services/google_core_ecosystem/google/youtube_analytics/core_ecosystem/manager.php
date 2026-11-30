<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreYoutubeAnalyticsManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("youtube_analytics");
    }
}

function google_youtube_analytics_core_manager(): GoogleCoreYoutubeAnalyticsManager
{
    return new GoogleCoreYoutubeAnalyticsManager();
}
