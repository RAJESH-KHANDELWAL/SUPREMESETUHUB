<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiCloudRunManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("cloud_run");
    }
}

function google_cloud_run_api_manager(): GoogleApiCloudRunManager
{
    return new GoogleApiCloudRunManager();
}
