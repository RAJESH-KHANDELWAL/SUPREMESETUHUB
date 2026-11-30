<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiCloudManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("cloud");
    }
}

function google_cloud_api_manager(): GoogleApiCloudManager
{
    return new GoogleApiCloudManager();
}
