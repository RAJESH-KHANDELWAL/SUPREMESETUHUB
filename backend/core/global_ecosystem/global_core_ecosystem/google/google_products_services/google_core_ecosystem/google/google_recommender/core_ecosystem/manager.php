<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleRecommenderCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_recommender");
    }
}

function google_google_recommender_core_manager(): GoogleCoreGoogleRecommenderCoreEcosystemManager
{
    return new GoogleCoreGoogleRecommenderCoreEcosystemManager();
}
