<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreFirebaseCloudMessagingManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("firebase_cloud_messaging");
    }
}

function google_firebase_cloud_messaging_core_manager(): GoogleCoreFirebaseCloudMessagingManager
{
    return new GoogleCoreFirebaseCloudMessagingManager();
}
