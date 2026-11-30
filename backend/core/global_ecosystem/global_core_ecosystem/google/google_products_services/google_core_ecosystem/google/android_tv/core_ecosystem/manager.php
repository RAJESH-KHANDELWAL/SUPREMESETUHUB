<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleAndroidTvCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("android_tv");
    }
}

function google_android_tv_core_manager(): GoogleCoreGoogleAndroidTvCoreEcosystemManager
{
    return new GoogleCoreGoogleAndroidTvCoreEcosystemManager();
}
