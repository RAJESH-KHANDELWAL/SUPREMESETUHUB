<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleBackupAndDrServiceCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_backup_and_dr_service");
    }
}

function google_google_backup_and_dr_service_api_manager(): GoogleApiGoogleBackupAndDrServiceCoreEcosystemManager
{
    return new GoogleApiGoogleBackupAndDrServiceCoreEcosystemManager();
}
