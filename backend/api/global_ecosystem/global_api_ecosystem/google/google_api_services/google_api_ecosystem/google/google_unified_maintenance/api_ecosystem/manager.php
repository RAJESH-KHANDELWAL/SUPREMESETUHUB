<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleUnifiedMaintenanceCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_unified_maintenance");
    }
}

function google_google_unified_maintenance_api_manager(): GoogleApiGoogleUnifiedMaintenanceCoreEcosystemManager
{
    return new GoogleApiGoogleUnifiedMaintenanceCoreEcosystemManager();
}
