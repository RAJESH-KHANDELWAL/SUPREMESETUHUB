<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleAndroidTvCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("android_tv");
    }
}

function google_android_tv_api_manager(): GoogleApiGoogleAndroidTvCoreEcosystemManager
{
    return new GoogleApiGoogleAndroidTvCoreEcosystemManager();
}
