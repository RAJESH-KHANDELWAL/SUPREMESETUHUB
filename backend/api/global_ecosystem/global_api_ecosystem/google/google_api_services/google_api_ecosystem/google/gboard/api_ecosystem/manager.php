<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleGboardCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("gboard");
    }
}

function google_gboard_api_manager(): GoogleApiGoogleGboardCoreEcosystemManager
{
    return new GoogleApiGoogleGboardCoreEcosystemManager();
}
