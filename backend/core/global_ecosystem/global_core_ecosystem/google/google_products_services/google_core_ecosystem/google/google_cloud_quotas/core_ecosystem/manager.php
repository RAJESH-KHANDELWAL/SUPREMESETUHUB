<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleCloudQuotasCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_cloud_quotas");
    }
}

function google_google_cloud_quotas_core_manager(): GoogleCoreGoogleCloudQuotasCoreEcosystemManager
{
    return new GoogleCoreGoogleCloudQuotasCoreEcosystemManager();
}
