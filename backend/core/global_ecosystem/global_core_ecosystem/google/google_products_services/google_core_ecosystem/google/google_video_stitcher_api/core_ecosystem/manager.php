<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleVideoStitcherApiCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_video_stitcher_api");
    }
}

function google_google_video_stitcher_api_core_manager(): GoogleCoreGoogleVideoStitcherApiCoreEcosystemManager
{
    return new GoogleCoreGoogleVideoStitcherApiCoreEcosystemManager();
}
