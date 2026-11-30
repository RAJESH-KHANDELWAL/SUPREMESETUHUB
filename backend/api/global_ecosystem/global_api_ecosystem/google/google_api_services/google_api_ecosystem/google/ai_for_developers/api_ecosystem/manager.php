<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleAiForDevelopersCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("ai_for_developers");
    }
}

function google_ai_for_developers_api_manager(): GoogleApiGoogleAiForDevelopersCoreEcosystemManager
{
    return new GoogleApiGoogleAiForDevelopersCoreEcosystemManager();
}
