<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleComputeEngineManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_compute_engine");
    }
}

function google_google_compute_engine_core_manager(): GoogleCoreGoogleComputeEngineManager
{
    return new GoogleCoreGoogleComputeEngineManager();
}
