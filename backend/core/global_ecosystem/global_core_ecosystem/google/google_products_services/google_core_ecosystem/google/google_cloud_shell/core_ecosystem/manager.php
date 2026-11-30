<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleCloudShellCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_cloud_shell");
    }
}

function google_google_cloud_shell_core_manager(): GoogleCoreGoogleCloudShellCoreEcosystemManager
{
    return new GoogleCoreGoogleCloudShellCoreEcosystemManager();
}
