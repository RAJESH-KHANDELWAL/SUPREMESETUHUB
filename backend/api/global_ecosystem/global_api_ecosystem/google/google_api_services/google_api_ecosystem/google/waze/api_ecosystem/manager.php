<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleWazeCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("waze");
    }
}

function google_waze_api_manager(): GoogleApiGoogleWazeCoreEcosystemManager
{
    return new GoogleApiGoogleWazeCoreEcosystemManager();
}
