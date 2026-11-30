<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreFirebasePerformanceManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("firebase_performance");
    }
}

function google_firebase_performance_core_manager(): GoogleCoreFirebasePerformanceManager
{
    return new GoogleCoreFirebasePerformanceManager();
}
