<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreCloudRunManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("cloud_run");
    }
}

function google_cloud_run_core_manager(): GoogleCoreCloudRunManager
{
    return new GoogleCoreCloudRunManager();
}
