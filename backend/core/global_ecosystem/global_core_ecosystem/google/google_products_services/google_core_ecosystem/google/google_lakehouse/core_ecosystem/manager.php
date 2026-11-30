<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleLakehouseCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_lakehouse");
    }
}

function google_google_lakehouse_core_manager(): GoogleCoreGoogleLakehouseCoreEcosystemManager
{
    return new GoogleCoreGoogleLakehouseCoreEcosystemManager();
}
