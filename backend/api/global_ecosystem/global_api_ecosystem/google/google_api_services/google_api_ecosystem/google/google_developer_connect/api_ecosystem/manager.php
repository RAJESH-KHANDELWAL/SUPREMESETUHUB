<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleDeveloperConnectCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_developer_connect");
    }
}

function google_google_developer_connect_api_manager(): GoogleApiGoogleDeveloperConnectCoreEcosystemManager
{
    return new GoogleApiGoogleDeveloperConnectCoreEcosystemManager();
}
