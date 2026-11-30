<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleAuthenticatorManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_authenticator");
    }
}

function google_google_authenticator_api_manager(): GoogleApiGoogleAuthenticatorManager
{
    return new GoogleApiGoogleAuthenticatorManager();
}
