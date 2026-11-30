<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleDualRunCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_dual_run");
    }
}

function google_google_dual_run_api_manager(): GoogleApiGoogleDualRunCoreEcosystemManager
{
    return new GoogleApiGoogleDualRunCoreEcosystemManager();
}
