<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleEndpointManagementManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_endpoint_management");
    }
}

function google_google_endpoint_management_api_manager(): GoogleApiGoogleEndpointManagementManager
{
    return new GoogleApiGoogleEndpointManagementManager();
}
