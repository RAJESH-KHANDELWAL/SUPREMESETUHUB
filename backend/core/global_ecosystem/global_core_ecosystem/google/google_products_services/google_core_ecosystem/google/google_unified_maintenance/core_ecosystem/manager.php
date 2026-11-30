<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleUnifiedMaintenanceCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_unified_maintenance");
    }
}

function google_google_unified_maintenance_core_manager(): GoogleCoreGoogleUnifiedMaintenanceCoreEcosystemManager
{
    return new GoogleCoreGoogleUnifiedMaintenanceCoreEcosystemManager();
}
