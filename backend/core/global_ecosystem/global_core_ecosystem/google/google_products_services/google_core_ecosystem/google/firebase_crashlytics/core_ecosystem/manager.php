<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreFirebaseCrashlyticsManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("firebase_crashlytics");
    }
}

function google_firebase_crashlytics_core_manager(): GoogleCoreFirebaseCrashlyticsManager
{
    return new GoogleCoreFirebaseCrashlyticsManager();
}
