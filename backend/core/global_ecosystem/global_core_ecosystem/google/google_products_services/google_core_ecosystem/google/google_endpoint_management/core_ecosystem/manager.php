<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleEndpointManagementManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_endpoint_management");
    }
}

function google_google_endpoint_management_core_manager(): GoogleCoreGoogleEndpointManagementManager
{
    return new GoogleCoreGoogleEndpointManagementManager();
}
