<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreFirebaseAuthenticationManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("firebase_authentication");
    }
}

function google_firebase_authentication_core_manager(): GoogleCoreFirebaseAuthenticationManager
{
    return new GoogleCoreFirebaseAuthenticationManager();
}
