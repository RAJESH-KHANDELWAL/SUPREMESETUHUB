<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleArtifactRegistryManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_artifact_registry");
    }
}

function google_google_artifact_registry_core_manager(): GoogleCoreGoogleArtifactRegistryManager
{
    return new GoogleCoreGoogleArtifactRegistryManager();
}
