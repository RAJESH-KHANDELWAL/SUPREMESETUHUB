<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleRecommenderCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_recommender");
    }
}

function google_google_recommender_api_manager(): GoogleApiGoogleRecommenderCoreEcosystemManager
{
    return new GoogleApiGoogleRecommenderCoreEcosystemManager();
}
