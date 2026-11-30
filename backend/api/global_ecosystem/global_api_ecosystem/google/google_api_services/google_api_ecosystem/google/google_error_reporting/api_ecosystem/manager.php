<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleErrorReportingCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_error_reporting");
    }
}

function google_google_error_reporting_api_manager(): GoogleApiGoogleErrorReportingCoreEcosystemManager
{
    return new GoogleApiGoogleErrorReportingCoreEcosystemManager();
}
