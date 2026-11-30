<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleSafeBrowsingManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_safe_browsing");
    }
}

function google_google_safe_browsing_api_manager(): GoogleApiGoogleSafeBrowsingManager
{
    return new GoogleApiGoogleSafeBrowsingManager();
}
