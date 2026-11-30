<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleComputeEngineManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_compute_engine");
    }
}

function google_google_compute_engine_api_manager(): GoogleApiGoogleComputeEngineManager
{
    return new GoogleApiGoogleComputeEngineManager();
}
