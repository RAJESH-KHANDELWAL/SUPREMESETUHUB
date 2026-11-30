<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleChromeCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("chrome");
    }
}

function google_chrome_api_manager(): GoogleApiGoogleChromeCoreEcosystemManager
{
    return new GoogleApiGoogleChromeCoreEcosystemManager();
}
