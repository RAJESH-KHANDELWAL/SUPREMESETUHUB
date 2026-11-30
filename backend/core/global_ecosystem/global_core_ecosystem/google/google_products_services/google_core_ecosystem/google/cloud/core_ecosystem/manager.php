<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreCloudManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("cloud");
    }
}

function google_cloud_core_manager(): GoogleCoreCloudManager
{
    return new GoogleCoreCloudManager();
}
