<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiFirebaseCrashlyticsManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("firebase_crashlytics");
    }
}

function google_firebase_crashlytics_api_manager(): GoogleApiFirebaseCrashlyticsManager
{
    return new GoogleApiFirebaseCrashlyticsManager();
}
