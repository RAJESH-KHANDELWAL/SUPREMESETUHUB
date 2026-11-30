<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleAssistantCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_assistant");
    }
}

function google_google_assistant_api_manager(): GoogleApiGoogleAssistantCoreEcosystemManager
{
    return new GoogleApiGoogleAssistantCoreEcosystemManager();
}
