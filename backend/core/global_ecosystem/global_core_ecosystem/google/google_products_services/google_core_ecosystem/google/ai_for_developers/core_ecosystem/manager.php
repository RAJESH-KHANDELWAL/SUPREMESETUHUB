<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleAiForDevelopersCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("ai_for_developers");
    }
}

function google_ai_for_developers_core_manager(): GoogleCoreGoogleAiForDevelopersCoreEcosystemManager
{
    return new GoogleCoreGoogleAiForDevelopersCoreEcosystemManager();
}
