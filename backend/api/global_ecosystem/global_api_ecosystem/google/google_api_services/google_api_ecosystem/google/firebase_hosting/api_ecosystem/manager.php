<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiFirebaseHostingManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("firebase_hosting");
    }
}

function google_firebase_hosting_api_manager(): GoogleApiFirebaseHostingManager
{
    return new GoogleApiFirebaseHostingManager();
}
