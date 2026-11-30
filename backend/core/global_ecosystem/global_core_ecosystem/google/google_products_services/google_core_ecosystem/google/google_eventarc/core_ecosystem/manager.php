<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleEventarcCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_eventarc");
    }
}

function google_google_eventarc_core_manager(): GoogleCoreGoogleEventarcCoreEcosystemManager
{
    return new GoogleCoreGoogleEventarcCoreEcosystemManager();
}
