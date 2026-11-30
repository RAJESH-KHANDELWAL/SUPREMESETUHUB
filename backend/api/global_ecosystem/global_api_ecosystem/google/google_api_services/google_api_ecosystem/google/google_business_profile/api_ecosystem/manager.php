<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleBusinessProfileManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_business_profile");
    }
}

function google_google_business_profile_api_manager(): GoogleApiGoogleBusinessProfileManager
{
    return new GoogleApiGoogleBusinessProfileManager();
}
