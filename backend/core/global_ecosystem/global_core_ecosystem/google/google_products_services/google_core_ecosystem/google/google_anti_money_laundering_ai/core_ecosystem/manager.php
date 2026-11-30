<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleAntiMoneyLaunderingAiCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_anti_money_laundering_ai");
    }
}

function google_google_anti_money_laundering_ai_core_manager(): GoogleCoreGoogleAntiMoneyLaunderingAiCoreEcosystemManager
{
    return new GoogleCoreGoogleAntiMoneyLaunderingAiCoreEcosystemManager();
}
