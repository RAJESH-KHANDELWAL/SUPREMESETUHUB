<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleGooglebookCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("googlebook");
    }
}

function google_googlebook_core_manager(): GoogleCoreGoogleGooglebookCoreEcosystemManager
{
    return new GoogleCoreGoogleGooglebookCoreEcosystemManager();
}
