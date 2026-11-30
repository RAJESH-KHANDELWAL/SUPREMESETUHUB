<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiFirebaseManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("firebase");
    }
}

function google_firebase_api_manager(): GoogleApiFirebaseManager
{
    return new GoogleApiFirebaseManager();
}
