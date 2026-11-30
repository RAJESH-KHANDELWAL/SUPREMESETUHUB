<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleAdsenseManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_adsense");
    }
}

function google_google_adsense_api_manager(): GoogleApiGoogleAdsenseManager
{
    return new GoogleApiGoogleAdsenseManager();
}
