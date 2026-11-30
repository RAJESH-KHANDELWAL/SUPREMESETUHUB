<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleDualRunCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_dual_run");
    }
}

function google_google_dual_run_core_manager(): GoogleCoreGoogleDualRunCoreEcosystemManager
{
    return new GoogleCoreGoogleDualRunCoreEcosystemManager();
}
