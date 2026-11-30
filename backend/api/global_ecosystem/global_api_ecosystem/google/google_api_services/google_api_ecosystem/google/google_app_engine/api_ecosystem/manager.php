<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleAppEngineManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_app_engine");
    }
}

function google_google_app_engine_api_manager(): GoogleApiGoogleAppEngineManager
{
    return new GoogleApiGoogleAppEngineManager();
}
