<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleWebCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_web");
    }
}

function google_google_web_api_manager(): GoogleApiGoogleWebCoreEcosystemManager
{
    return new GoogleApiGoogleWebCoreEcosystemManager();
}
