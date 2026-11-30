<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreFirebaseAppDistributionManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("firebase_app_distribution");
    }
}

function google_firebase_app_distribution_core_manager(): GoogleCoreFirebaseAppDistributionManager
{
    return new GoogleCoreFirebaseAppDistributionManager();
}
