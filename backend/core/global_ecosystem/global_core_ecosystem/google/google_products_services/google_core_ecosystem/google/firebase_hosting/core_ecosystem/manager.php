<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreFirebaseHostingManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("firebase_hosting");
    }
}

function google_firebase_hosting_core_manager(): GoogleCoreFirebaseHostingManager
{
    return new GoogleCoreFirebaseHostingManager();
}
