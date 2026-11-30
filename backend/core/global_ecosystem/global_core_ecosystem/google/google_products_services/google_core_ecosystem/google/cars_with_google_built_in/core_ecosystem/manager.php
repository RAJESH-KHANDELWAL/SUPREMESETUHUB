<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleCarsWithGoogleBuiltInCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("cars_with_google_built_in");
    }
}

function google_cars_with_google_built_in_core_manager(): GoogleCoreGoogleCarsWithGoogleBuiltInCoreEcosystemManager
{
    return new GoogleCoreGoogleCarsWithGoogleBuiltInCoreEcosystemManager();
}
