<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleBusinessProfileManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_business_profile");
    }
}

function google_google_business_profile_core_manager(): GoogleCoreGoogleBusinessProfileManager
{
    return new GoogleCoreGoogleBusinessProfileManager();
}
