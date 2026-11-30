<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleAssistantCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_assistant");
    }
}

function google_google_assistant_core_manager(): GoogleCoreGoogleAssistantCoreEcosystemManager
{
    return new GoogleCoreGoogleAssistantCoreEcosystemManager();
}
