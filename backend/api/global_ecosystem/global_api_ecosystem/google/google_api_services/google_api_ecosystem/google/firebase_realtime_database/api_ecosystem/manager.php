<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiFirebaseRealtimeDatabaseManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("firebase_realtime_database");
    }
}

function google_firebase_realtime_database_api_manager(): GoogleApiFirebaseRealtimeDatabaseManager
{
    return new GoogleApiFirebaseRealtimeDatabaseManager();
}
