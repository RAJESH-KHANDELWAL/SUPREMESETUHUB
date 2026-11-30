<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleSecopsCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_secops");
    }
}

function google_google_secops_api_manager(): GoogleApiGoogleSecopsCoreEcosystemManager
{
    return new GoogleApiGoogleSecopsCoreEcosystemManager();
}
