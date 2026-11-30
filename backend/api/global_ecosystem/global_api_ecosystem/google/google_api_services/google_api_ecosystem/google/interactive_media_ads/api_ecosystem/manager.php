<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleInteractiveMediaAdsCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("interactive_media_ads");
    }
}

function google_interactive_media_ads_api_manager(): GoogleApiGoogleInteractiveMediaAdsCoreEcosystemManager
{
    return new GoogleApiGoogleInteractiveMediaAdsCoreEcosystemManager();
}
