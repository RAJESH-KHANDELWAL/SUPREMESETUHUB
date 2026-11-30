<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleSpectrumAccessSystemCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_spectrum_access_system");
    }
}

function google_google_spectrum_access_system_core_manager(): GoogleCoreGoogleSpectrumAccessSystemCoreEcosystemManager
{
    return new GoogleCoreGoogleSpectrumAccessSystemCoreEcosystemManager();
}
