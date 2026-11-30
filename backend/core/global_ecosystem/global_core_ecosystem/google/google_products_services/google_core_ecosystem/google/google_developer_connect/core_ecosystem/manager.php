<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleDeveloperConnectCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_developer_connect");
    }
}

function google_google_developer_connect_core_manager(): GoogleCoreGoogleDeveloperConnectCoreEcosystemManager
{
    return new GoogleCoreGoogleDeveloperConnectCoreEcosystemManager();
}
