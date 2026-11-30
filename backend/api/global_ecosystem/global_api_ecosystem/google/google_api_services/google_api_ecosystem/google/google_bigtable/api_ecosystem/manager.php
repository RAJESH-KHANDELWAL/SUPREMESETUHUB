<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleBigtableCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_bigtable");
    }
}

function google_google_bigtable_api_manager(): GoogleApiGoogleBigtableCoreEcosystemManager
{
    return new GoogleApiGoogleBigtableCoreEcosystemManager();
}
