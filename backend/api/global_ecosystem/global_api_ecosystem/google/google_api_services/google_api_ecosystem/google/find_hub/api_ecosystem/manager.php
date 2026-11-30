<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleFindHubCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("find_hub");
    }
}

function google_find_hub_api_manager(): GoogleApiGoogleFindHubCoreEcosystemManager
{
    return new GoogleApiGoogleFindHubCoreEcosystemManager();
}
