<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreCloudFunctionsManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("cloud_functions");
    }
}

function google_cloud_functions_core_manager(): GoogleCoreCloudFunctionsManager
{
    return new GoogleCoreCloudFunctionsManager();
}
