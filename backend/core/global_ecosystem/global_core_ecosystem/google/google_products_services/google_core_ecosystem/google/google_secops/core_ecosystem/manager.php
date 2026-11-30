<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleSecopsCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_secops");
    }
}

function google_google_secops_core_manager(): GoogleCoreGoogleSecopsCoreEcosystemManager
{
    return new GoogleCoreGoogleSecopsCoreEcosystemManager();
}
