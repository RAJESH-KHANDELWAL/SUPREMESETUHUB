<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleSpannerOmniCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_spanner_omni");
    }
}

function google_google_spanner_omni_api_manager(): GoogleApiGoogleSpannerOmniCoreEcosystemManager
{
    return new GoogleApiGoogleSpannerOmniCoreEcosystemManager();
}
