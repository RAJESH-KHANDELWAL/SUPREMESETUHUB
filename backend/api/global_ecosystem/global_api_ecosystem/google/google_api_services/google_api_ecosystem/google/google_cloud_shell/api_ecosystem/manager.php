<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleCloudShellCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_cloud_shell");
    }
}

function google_google_cloud_shell_api_manager(): GoogleApiGoogleCloudShellCoreEcosystemManager
{
    return new GoogleApiGoogleCloudShellCoreEcosystemManager();
}
