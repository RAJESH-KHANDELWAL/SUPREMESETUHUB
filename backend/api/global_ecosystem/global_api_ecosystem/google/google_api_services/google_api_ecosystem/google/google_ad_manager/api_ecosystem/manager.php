<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleAdManagerManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_ad_manager");
    }
}

function google_google_ad_manager_api_manager(): GoogleApiGoogleAdManagerManager
{
    return new GoogleApiGoogleAdManagerManager();
}
