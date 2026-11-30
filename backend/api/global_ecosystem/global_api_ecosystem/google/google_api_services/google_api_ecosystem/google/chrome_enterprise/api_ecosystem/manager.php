<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleChromeEnterpriseCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("chrome_enterprise");
    }
}

function google_chrome_enterprise_api_manager(): GoogleApiGoogleChromeEnterpriseCoreEcosystemManager
{
    return new GoogleApiGoogleChromeEnterpriseCoreEcosystemManager();
}
