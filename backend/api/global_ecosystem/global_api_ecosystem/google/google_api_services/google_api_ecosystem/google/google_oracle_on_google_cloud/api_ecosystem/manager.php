<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleOracleOnGoogleCloudCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_oracle_on_google_cloud");
    }
}

function google_google_oracle_on_google_cloud_api_manager(): GoogleApiGoogleOracleOnGoogleCloudCoreEcosystemManager
{
    return new GoogleApiGoogleOracleOnGoogleCloudCoreEcosystemManager();
}
