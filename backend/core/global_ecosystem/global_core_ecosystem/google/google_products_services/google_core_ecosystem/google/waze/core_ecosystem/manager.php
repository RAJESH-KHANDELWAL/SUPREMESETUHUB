<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleWazeCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("waze");
    }
}

function google_waze_core_manager(): GoogleCoreGoogleWazeCoreEcosystemManager
{
    return new GoogleCoreGoogleWazeCoreEcosystemManager();
}
