<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleCloudDomainsCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_cloud_domains");
    }
}

function google_google_cloud_domains_api_manager(): GoogleApiGoogleCloudDomainsCoreEcosystemManager
{
    return new GoogleApiGoogleCloudDomainsCoreEcosystemManager();
}
