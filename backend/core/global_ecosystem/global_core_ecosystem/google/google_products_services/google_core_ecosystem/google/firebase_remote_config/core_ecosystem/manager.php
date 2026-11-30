<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreFirebaseRemoteConfigManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("firebase_remote_config");
    }
}

function google_firebase_remote_config_core_manager(): GoogleCoreFirebaseRemoteConfigManager
{
    return new GoogleCoreFirebaseRemoteConfigManager();
}
