<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleManufacturingDataEngineCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_manufacturing_data_engine");
    }
}

function google_google_manufacturing_data_engine_core_manager(): GoogleCoreGoogleManufacturingDataEngineCoreEcosystemManager
{
    return new GoogleCoreGoogleManufacturingDataEngineCoreEcosystemManager();
}
