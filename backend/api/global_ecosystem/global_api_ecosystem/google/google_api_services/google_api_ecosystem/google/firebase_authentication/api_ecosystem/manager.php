<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiFirebaseAuthenticationManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("firebase_authentication");
    }
}

function google_firebase_authentication_api_manager(): GoogleApiFirebaseAuthenticationManager
{
    return new GoogleApiFirebaseAuthenticationManager();
}
