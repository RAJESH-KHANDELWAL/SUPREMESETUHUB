<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleAndroidAutoCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("android_auto");
    }
}

function google_android_auto_api_manager(): GoogleApiGoogleAndroidAutoCoreEcosystemManager
{
    return new GoogleApiGoogleAndroidAutoCoreEcosystemManager();
}
