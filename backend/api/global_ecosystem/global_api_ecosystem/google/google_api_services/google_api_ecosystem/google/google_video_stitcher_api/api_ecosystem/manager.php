<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleVideoStitcherApiCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_video_stitcher_api");
    }
}

function google_google_video_stitcher_api_api_manager(): GoogleApiGoogleVideoStitcherApiCoreEcosystemManager
{
    return new GoogleApiGoogleVideoStitcherApiCoreEcosystemManager();
}
