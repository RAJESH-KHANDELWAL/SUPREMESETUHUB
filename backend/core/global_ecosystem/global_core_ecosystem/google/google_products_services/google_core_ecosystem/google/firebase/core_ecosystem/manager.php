<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreFirebaseManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("firebase");
    }
}

function google_firebase_core_manager(): GoogleCoreFirebaseManager
{
    return new GoogleCoreFirebaseManager();
}
