<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleCarsWithGoogleBuiltInCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("cars_with_google_built_in");
    }
}

function google_cars_with_google_built_in_api_manager(): GoogleApiGoogleCarsWithGoogleBuiltInCoreEcosystemManager
{
    return new GoogleApiGoogleCarsWithGoogleBuiltInCoreEcosystemManager();
}
