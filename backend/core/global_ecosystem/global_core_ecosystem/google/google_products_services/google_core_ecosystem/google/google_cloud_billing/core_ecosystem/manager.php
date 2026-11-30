<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleCloudBillingCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_cloud_billing");
    }
}

function google_google_cloud_billing_core_manager(): GoogleCoreGoogleCloudBillingCoreEcosystemManager
{
    return new GoogleCoreGoogleCloudBillingCoreEcosystemManager();
}
