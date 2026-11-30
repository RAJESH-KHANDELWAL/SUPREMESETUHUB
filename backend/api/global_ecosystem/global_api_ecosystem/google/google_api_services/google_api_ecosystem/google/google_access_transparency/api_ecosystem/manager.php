<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleAccessTransparencyCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_access_transparency");
    }
}

function google_google_access_transparency_api_manager(): GoogleApiGoogleAccessTransparencyCoreEcosystemManager
{
    return new GoogleApiGoogleAccessTransparencyCoreEcosystemManager();
}
