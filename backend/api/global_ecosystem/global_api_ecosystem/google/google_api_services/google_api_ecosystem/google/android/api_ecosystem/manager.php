<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleAndroidCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("android");
    }
}

function google_android_api_manager(): GoogleApiGoogleAndroidCoreEcosystemManager
{
    return new GoogleApiGoogleAndroidCoreEcosystemManager();
}
