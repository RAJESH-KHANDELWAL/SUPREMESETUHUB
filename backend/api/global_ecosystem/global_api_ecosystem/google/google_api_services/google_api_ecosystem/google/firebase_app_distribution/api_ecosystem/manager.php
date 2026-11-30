<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiFirebaseAppDistributionManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("firebase_app_distribution");
    }
}

function google_firebase_app_distribution_api_manager(): GoogleApiFirebaseAppDistributionManager
{
    return new GoogleApiFirebaseAppDistributionManager();
}
