<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleMediaCdnCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_media_cdn");
    }
}

function google_google_media_cdn_api_manager(): GoogleApiGoogleMediaCdnCoreEcosystemManager
{
    return new GoogleApiGoogleMediaCdnCoreEcosystemManager();
}
