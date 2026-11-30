<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleAiHypercomputerCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_ai_hypercomputer");
    }
}

function google_google_ai_hypercomputer_api_manager(): GoogleApiGoogleAiHypercomputerCoreEcosystemManager
{
    return new GoogleApiGoogleAiHypercomputerCoreEcosystemManager();
}
