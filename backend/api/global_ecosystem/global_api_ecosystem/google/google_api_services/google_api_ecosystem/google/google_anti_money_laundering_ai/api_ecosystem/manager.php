<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleAntiMoneyLaunderingAiCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_anti_money_laundering_ai");
    }
}

function google_google_anti_money_laundering_ai_api_manager(): GoogleApiGoogleAntiMoneyLaunderingAiCoreEcosystemManager
{
    return new GoogleApiGoogleAntiMoneyLaunderingAiCoreEcosystemManager();
}
