<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleCloudBillingCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_cloud_billing");
    }
}

function google_google_cloud_billing_api_manager(): GoogleApiGoogleCloudBillingCoreEcosystemManager
{
    return new GoogleApiGoogleCloudBillingCoreEcosystemManager();
}
