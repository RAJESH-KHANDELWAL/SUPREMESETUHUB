<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleMemorystoreValkeyCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_memorystore_valkey");
    }
}

function google_google_memorystore_valkey_api_manager(): GoogleApiGoogleMemorystoreValkeyCoreEcosystemManager
{
    return new GoogleApiGoogleMemorystoreValkeyCoreEcosystemManager();
}
