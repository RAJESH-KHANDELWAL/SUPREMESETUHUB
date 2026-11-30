<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleAdmobManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_admob");
    }
}

function google_google_admob_api_manager(): GoogleApiGoogleAdmobManager
{
    return new GoogleApiGoogleAdmobManager();
}
