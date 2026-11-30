<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleSpannerCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_spanner");
    }
}

function google_google_spanner_api_manager(): GoogleApiGoogleSpannerCoreEcosystemManager
{
    return new GoogleApiGoogleSpannerCoreEcosystemManager();
}
