<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleErrorReportingCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_error_reporting");
    }
}

function google_google_error_reporting_core_manager(): GoogleCoreGoogleErrorReportingCoreEcosystemManager
{
    return new GoogleCoreGoogleErrorReportingCoreEcosystemManager();
}
