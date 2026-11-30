<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleCapacityPlannerCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_capacity_planner");
    }
}

function google_google_capacity_planner_core_manager(): GoogleCoreGoogleCapacityPlannerCoreEcosystemManager
{
    return new GoogleCoreGoogleCapacityPlannerCoreEcosystemManager();
}
