<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleApigeeCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_apigee");
    }
}

function google_google_apigee_core_manager(): GoogleCoreGoogleApigeeCoreEcosystemManager
{
    return new GoogleCoreGoogleApigeeCoreEcosystemManager();
}
