<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleArtifactRegistryManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_artifact_registry");
    }
}

function google_google_artifact_registry_api_manager(): GoogleApiGoogleArtifactRegistryManager
{
    return new GoogleApiGoogleArtifactRegistryManager();
}
