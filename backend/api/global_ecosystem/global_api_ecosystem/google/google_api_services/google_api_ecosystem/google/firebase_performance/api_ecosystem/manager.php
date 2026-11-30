<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiFirebasePerformanceManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("firebase_performance");
    }
}

function google_firebase_performance_api_manager(): GoogleApiFirebasePerformanceManager
{
    return new GoogleApiFirebasePerformanceManager();
}
