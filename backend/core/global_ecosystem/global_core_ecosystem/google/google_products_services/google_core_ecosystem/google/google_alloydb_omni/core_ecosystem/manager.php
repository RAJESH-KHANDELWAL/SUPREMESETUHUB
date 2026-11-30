<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleAlloydbOmniCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_alloydb_omni");
    }
}

function google_google_alloydb_omni_core_manager(): GoogleCoreGoogleAlloydbOmniCoreEcosystemManager
{
    return new GoogleCoreGoogleAlloydbOmniCoreEcosystemManager();
}
