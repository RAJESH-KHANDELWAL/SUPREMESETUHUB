<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleSpectrumAccessSystemCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_spectrum_access_system");
    }
}

function google_google_spectrum_access_system_api_manager(): GoogleApiGoogleSpectrumAccessSystemCoreEcosystemManager
{
    return new GoogleApiGoogleSpectrumAccessSystemCoreEcosystemManager();
}
