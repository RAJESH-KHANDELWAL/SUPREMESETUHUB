<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleVideoIntelligenceManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_video_intelligence");
    }
}

function google_google_video_intelligence_core_manager(): GoogleCoreGoogleVideoIntelligenceManager
{
    return new GoogleCoreGoogleVideoIntelligenceManager();
}
