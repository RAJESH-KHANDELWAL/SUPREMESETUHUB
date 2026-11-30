<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleAndroidCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("android");
    }
}

function google_android_core_manager(): GoogleCoreGoogleAndroidCoreEcosystemManager
{
    return new GoogleCoreGoogleAndroidCoreEcosystemManager();
}
