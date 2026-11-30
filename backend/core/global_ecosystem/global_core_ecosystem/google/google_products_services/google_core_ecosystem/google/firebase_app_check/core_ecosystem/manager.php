<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreFirebaseAppCheckManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("firebase_app_check");
    }
}

function google_firebase_app_check_core_manager(): GoogleCoreFirebaseAppCheckManager
{
    return new GoogleCoreFirebaseAppCheckManager();
}
