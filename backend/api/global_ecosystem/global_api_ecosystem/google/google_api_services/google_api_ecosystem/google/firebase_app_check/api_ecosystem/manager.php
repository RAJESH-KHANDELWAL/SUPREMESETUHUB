<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiFirebaseAppCheckManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("firebase_app_check");
    }
}

function google_firebase_app_check_api_manager(): GoogleApiFirebaseAppCheckManager
{
    return new GoogleApiFirebaseAppCheckManager();
}
