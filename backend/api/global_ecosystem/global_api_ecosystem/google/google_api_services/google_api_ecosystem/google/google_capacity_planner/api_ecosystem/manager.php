<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleCapacityPlannerCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_capacity_planner");
    }
}

function google_google_capacity_planner_api_manager(): GoogleApiGoogleCapacityPlannerCoreEcosystemManager
{
    return new GoogleApiGoogleCapacityPlannerCoreEcosystemManager();
}
