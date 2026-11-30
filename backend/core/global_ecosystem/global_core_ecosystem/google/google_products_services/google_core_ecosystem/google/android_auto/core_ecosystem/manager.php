<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleAndroidAutoCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("android_auto");
    }
}

function google_android_auto_core_manager(): GoogleCoreGoogleAndroidAutoCoreEcosystemManager
{
    return new GoogleCoreGoogleAndroidAutoCoreEcosystemManager();
}
