<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleAdsManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_ads");
    }
}

function google_google_ads_core_manager(): GoogleCoreGoogleAdsManager
{
    return new GoogleCoreGoogleAdsManager();
}
