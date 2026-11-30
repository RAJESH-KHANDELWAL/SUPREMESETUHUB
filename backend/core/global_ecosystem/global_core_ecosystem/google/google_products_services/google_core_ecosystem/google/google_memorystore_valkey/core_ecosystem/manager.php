<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleMemorystoreValkeyCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_memorystore_valkey");
    }
}

function google_google_memorystore_valkey_core_manager(): GoogleCoreGoogleMemorystoreValkeyCoreEcosystemManager
{
    return new GoogleCoreGoogleMemorystoreValkeyCoreEcosystemManager();
}
