<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiCloudFunctionsManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("cloud_functions");
    }
}

function google_cloud_functions_api_manager(): GoogleApiCloudFunctionsManager
{
    return new GoogleApiCloudFunctionsManager();
}
