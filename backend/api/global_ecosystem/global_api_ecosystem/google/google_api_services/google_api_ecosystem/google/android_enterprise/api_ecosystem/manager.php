<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleAndroidEnterpriseCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("android_enterprise");
    }
}

function google_android_enterprise_api_manager(): GoogleApiGoogleAndroidEnterpriseCoreEcosystemManager
{
    return new GoogleApiGoogleAndroidEnterpriseCoreEcosystemManager();
}
