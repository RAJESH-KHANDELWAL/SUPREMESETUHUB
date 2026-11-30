<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleAlloydbOmniCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_alloydb_omni");
    }
}

function google_google_alloydb_omni_api_manager(): GoogleApiGoogleAlloydbOmniCoreEcosystemManager
{
    return new GoogleApiGoogleAlloydbOmniCoreEcosystemManager();
}
