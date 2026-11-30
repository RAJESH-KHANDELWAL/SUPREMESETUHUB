<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleInfraManagerCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_infra_manager");
    }
}

function google_google_infra_manager_core_manager(): GoogleCoreGoogleInfraManagerCoreEcosystemManager
{
    return new GoogleCoreGoogleInfraManagerCoreEcosystemManager();
}
