<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreCloudFirestoreManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("cloud_firestore");
    }
}

function google_cloud_firestore_core_manager(): GoogleCoreCloudFirestoreManager
{
    return new GoogleCoreCloudFirestoreManager();
}
