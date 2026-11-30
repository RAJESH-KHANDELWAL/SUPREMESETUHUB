<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleAppDesignCenterCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_app_design_center");
    }
}

function google_google_app_design_center_api_manager(): GoogleApiGoogleAppDesignCenterCoreEcosystemManager
{
    return new GoogleApiGoogleAppDesignCenterCoreEcosystemManager();
}
