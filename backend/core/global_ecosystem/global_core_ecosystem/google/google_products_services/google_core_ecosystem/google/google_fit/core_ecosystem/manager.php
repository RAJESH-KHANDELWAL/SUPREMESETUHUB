<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleFitCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_fit");
    }
}

function google_google_fit_core_manager(): GoogleCoreGoogleFitCoreEcosystemManager
{
    return new GoogleCoreGoogleFitCoreEcosystemManager();
}
