<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleRecommendationsAiManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_recommendations_ai");
    }
}

function google_google_recommendations_ai_core_manager(): GoogleCoreGoogleRecommendationsAiManager
{
    return new GoogleCoreGoogleRecommendationsAiManager();
}
