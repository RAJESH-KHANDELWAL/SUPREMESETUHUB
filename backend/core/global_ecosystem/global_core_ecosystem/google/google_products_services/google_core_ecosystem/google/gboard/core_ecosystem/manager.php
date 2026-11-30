<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleGboardCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("gboard");
    }
}

function google_gboard_core_manager(): GoogleCoreGoogleGboardCoreEcosystemManager
{
    return new GoogleCoreGoogleGboardCoreEcosystemManager();
}
