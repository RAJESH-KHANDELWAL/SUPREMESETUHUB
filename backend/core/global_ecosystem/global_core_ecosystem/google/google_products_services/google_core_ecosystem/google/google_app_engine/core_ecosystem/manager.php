<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleAppEngineManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_app_engine");
    }
}

function google_google_app_engine_core_manager(): GoogleCoreGoogleAppEngineManager
{
    return new GoogleCoreGoogleAppEngineManager();
}
