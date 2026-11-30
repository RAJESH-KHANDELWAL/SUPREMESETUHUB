<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleCloudQuotasCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_cloud_quotas");
    }
}

function google_google_cloud_quotas_api_manager(): GoogleApiGoogleCloudQuotasCoreEcosystemManager
{
    return new GoogleApiGoogleCloudQuotasCoreEcosystemManager();
}
