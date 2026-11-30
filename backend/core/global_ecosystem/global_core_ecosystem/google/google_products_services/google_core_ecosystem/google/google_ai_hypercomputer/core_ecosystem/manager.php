<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleAiHypercomputerCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_ai_hypercomputer");
    }
}

function google_google_ai_hypercomputer_core_manager(): GoogleCoreGoogleAiHypercomputerCoreEcosystemManager
{
    return new GoogleCoreGoogleAiHypercomputerCoreEcosystemManager();
}
