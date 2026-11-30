<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleManufacturingDataEngineCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_manufacturing_data_engine");
    }
}

function google_google_manufacturing_data_engine_api_manager(): GoogleApiGoogleManufacturingDataEngineCoreEcosystemManager
{
    return new GoogleApiGoogleManufacturingDataEngineCoreEcosystemManager();
}
