<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreFirebaseRealtimeDatabaseManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("firebase_realtime_database");
    }
}

function google_firebase_realtime_database_core_manager(): GoogleCoreFirebaseRealtimeDatabaseManager
{
    return new GoogleCoreFirebaseRealtimeDatabaseManager();
}
