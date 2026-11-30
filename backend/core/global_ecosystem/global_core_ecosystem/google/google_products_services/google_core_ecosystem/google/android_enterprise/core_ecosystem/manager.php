<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleAndroidEnterpriseCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("android_enterprise");
    }
}

function google_android_enterprise_core_manager(): GoogleCoreGoogleAndroidEnterpriseCoreEcosystemManager
{
    return new GoogleCoreGoogleAndroidEnterpriseCoreEcosystemManager();
}
