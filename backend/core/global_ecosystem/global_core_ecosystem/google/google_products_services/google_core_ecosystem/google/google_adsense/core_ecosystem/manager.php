<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleAdsenseManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_adsense");
    }
}

function google_google_adsense_core_manager(): GoogleCoreGoogleAdsenseManager
{
    return new GoogleCoreGoogleAdsenseManager();
}
