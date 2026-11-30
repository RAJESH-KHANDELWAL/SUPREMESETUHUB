<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleCloudIamManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_cloud_iam");
    }
}

function google_google_cloud_iam_api_manager(): GoogleApiGoogleCloudIamManager
{
    return new GoogleApiGoogleCloudIamManager();
}
