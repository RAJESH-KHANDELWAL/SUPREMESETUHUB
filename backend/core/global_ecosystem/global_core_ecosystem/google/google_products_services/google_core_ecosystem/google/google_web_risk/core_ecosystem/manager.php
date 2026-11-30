<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleWebRiskCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_web_risk");
    }
}

function google_google_web_risk_core_manager(): GoogleCoreGoogleWebRiskCoreEcosystemManager
{
    return new GoogleCoreGoogleWebRiskCoreEcosystemManager();
}
