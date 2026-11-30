<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleSpannerCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_spanner");
    }
}

function google_google_spanner_core_manager(): GoogleCoreGoogleSpannerCoreEcosystemManager
{
    return new GoogleCoreGoogleSpannerCoreEcosystemManager();
}
