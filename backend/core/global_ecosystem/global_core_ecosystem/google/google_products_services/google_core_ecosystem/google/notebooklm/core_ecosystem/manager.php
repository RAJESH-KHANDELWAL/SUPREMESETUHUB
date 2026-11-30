<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleNotebooklmCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("notebooklm");
    }
}

function google_notebooklm_core_manager(): GoogleCoreGoogleNotebooklmCoreEcosystemManager
{
    return new GoogleCoreGoogleNotebooklmCoreEcosystemManager();
}
