<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiFirebaseCloudMessagingManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("firebase_cloud_messaging");
    }
}

function google_firebase_cloud_messaging_api_manager(): GoogleApiFirebaseCloudMessagingManager
{
    return new GoogleApiFirebaseCloudMessagingManager();
}
