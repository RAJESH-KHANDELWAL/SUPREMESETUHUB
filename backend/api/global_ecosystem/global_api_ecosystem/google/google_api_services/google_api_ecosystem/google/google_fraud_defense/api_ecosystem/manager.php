<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleFraudDefenseCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_fraud_defense");
    }
}

function google_google_fraud_defense_api_manager(): GoogleApiGoogleFraudDefenseCoreEcosystemManager
{
    return new GoogleApiGoogleFraudDefenseCoreEcosystemManager();
}
