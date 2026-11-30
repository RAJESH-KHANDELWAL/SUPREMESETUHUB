<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleCloudTraceCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_cloud_trace");
    }
}

function google_google_cloud_trace_api_manager(): GoogleApiGoogleCloudTraceCoreEcosystemManager
{
    return new GoogleApiGoogleCloudTraceCoreEcosystemManager();
}
