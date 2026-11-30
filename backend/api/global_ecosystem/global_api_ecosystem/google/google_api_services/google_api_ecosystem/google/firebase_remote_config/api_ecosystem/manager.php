<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiFirebaseRemoteConfigManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("firebase_remote_config");
    }
}

function google_firebase_remote_config_api_manager(): GoogleApiFirebaseRemoteConfigManager
{
    return new GoogleApiFirebaseRemoteConfigManager();
}
