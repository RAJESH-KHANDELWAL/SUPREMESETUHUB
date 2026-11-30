<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleChromeosCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("chromeos");
    }
}

function google_chromeos_core_manager(): GoogleCoreGoogleChromeosCoreEcosystemManager
{
    return new GoogleCoreGoogleChromeosCoreEcosystemManager();
}
