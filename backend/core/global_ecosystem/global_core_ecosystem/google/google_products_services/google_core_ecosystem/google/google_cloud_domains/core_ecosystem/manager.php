<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleCloudDomainsCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_cloud_domains");
    }
}

function google_google_cloud_domains_core_manager(): GoogleCoreGoogleCloudDomainsCoreEcosystemManager
{
    return new GoogleCoreGoogleCloudDomainsCoreEcosystemManager();
}
