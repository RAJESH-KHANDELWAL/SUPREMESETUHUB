<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleAlloydbCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_alloydb");
    }
}

function google_google_alloydb_core_manager(): GoogleCoreGoogleAlloydbCoreEcosystemManager
{
    return new GoogleCoreGoogleAlloydbCoreEcosystemManager();
}
