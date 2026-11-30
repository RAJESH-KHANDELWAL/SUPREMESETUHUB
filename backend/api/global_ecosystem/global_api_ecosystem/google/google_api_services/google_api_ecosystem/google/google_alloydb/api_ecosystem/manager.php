<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleAlloydbCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_alloydb");
    }
}

function google_google_alloydb_api_manager(): GoogleApiGoogleAlloydbCoreEcosystemManager
{
    return new GoogleApiGoogleAlloydbCoreEcosystemManager();
}
