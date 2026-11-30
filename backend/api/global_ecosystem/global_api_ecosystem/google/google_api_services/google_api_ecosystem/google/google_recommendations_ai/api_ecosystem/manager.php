<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleRecommendationsAiManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_recommendations_ai");
    }
}

function google_google_recommendations_ai_api_manager(): GoogleApiGoogleRecommendationsAiManager
{
    return new GoogleApiGoogleRecommendationsAiManager();
}
