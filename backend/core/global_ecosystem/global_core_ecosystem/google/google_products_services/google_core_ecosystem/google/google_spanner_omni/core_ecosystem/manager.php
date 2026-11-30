<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleSpannerOmniCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_spanner_omni");
    }
}

function google_google_spanner_omni_core_manager(): GoogleCoreGoogleSpannerOmniCoreEcosystemManager
{
    return new GoogleCoreGoogleSpannerOmniCoreEcosystemManager();
}
