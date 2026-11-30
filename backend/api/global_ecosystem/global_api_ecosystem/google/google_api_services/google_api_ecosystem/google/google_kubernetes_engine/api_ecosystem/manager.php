<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleKubernetesEngineManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_kubernetes_engine");
    }
}

function google_google_kubernetes_engine_api_manager(): GoogleApiGoogleKubernetesEngineManager
{
    return new GoogleApiGoogleKubernetesEngineManager();
}
