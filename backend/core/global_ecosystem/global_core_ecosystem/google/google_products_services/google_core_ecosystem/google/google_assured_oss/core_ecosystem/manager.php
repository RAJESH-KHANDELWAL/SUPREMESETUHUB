<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleAssuredOssCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_assured_oss");
    }
}

function google_google_assured_oss_core_manager(): GoogleCoreGoogleAssuredOssCoreEcosystemManager
{
    return new GoogleCoreGoogleAssuredOssCoreEcosystemManager();
}
