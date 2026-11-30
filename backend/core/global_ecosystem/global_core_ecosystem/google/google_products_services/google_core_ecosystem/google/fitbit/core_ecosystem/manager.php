<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleFitbitCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("fitbit");
    }
}

function google_fitbit_core_manager(): GoogleCoreGoogleFitbitCoreEcosystemManager
{
    return new GoogleCoreGoogleFitbitCoreEcosystemManager();
}
