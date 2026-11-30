<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleFindHubCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("find_hub");
    }
}

function google_find_hub_core_manager(): GoogleCoreGoogleFindHubCoreEcosystemManager
{
    return new GoogleCoreGoogleFindHubCoreEcosystemManager();
}
