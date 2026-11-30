<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiCloudFirestoreManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("cloud_firestore");
    }
}

function google_cloud_firestore_api_manager(): GoogleApiCloudFirestoreManager
{
    return new GoogleApiCloudFirestoreManager();
}
