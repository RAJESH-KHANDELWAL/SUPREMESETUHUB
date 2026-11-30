<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleFilesByGoogleCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("files_by_google");
    }
}

function google_files_by_google_core_manager(): GoogleCoreGoogleFilesByGoogleCoreEcosystemManager
{
    return new GoogleCoreGoogleFilesByGoogleCoreEcosystemManager();
}
