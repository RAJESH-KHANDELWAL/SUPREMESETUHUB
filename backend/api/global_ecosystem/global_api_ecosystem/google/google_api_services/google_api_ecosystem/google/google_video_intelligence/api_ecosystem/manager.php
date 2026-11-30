<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleVideoIntelligenceManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_video_intelligence");
    }
}

function google_google_video_intelligence_api_manager(): GoogleApiGoogleVideoIntelligenceManager
{
    return new GoogleApiGoogleVideoIntelligenceManager();
}
