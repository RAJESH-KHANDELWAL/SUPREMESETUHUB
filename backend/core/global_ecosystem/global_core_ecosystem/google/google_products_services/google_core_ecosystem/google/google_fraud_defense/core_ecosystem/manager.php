<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleFraudDefenseCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_fraud_defense");
    }
}

function google_google_fraud_defense_core_manager(): GoogleCoreGoogleFraudDefenseCoreEcosystemManager
{
    return new GoogleCoreGoogleFraudDefenseCoreEcosystemManager();
}
