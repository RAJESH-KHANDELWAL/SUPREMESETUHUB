<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleLakehouseCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_lakehouse");
    }
}

function google_google_lakehouse_api_manager(): GoogleApiGoogleLakehouseCoreEcosystemManager
{
    return new GoogleApiGoogleLakehouseCoreEcosystemManager();
}
