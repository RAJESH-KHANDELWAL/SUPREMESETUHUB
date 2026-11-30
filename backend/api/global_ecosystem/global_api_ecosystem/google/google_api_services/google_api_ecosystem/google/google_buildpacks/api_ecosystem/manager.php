<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleBuildpacksCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_buildpacks");
    }
}

function google_google_buildpacks_api_manager(): GoogleApiGoogleBuildpacksCoreEcosystemManager
{
    return new GoogleApiGoogleBuildpacksCoreEcosystemManager();
}
