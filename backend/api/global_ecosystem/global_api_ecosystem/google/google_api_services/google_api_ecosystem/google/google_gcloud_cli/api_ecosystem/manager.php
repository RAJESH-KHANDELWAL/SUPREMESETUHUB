<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleGcloudCliCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_gcloud_cli");
    }
}

function google_google_gcloud_cli_api_manager(): GoogleApiGoogleGcloudCliCoreEcosystemManager
{
    return new GoogleApiGoogleGcloudCliCoreEcosystemManager();
}
