<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleTvStreamerCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_tv_streamer");
    }
}

function google_google_tv_streamer_core_manager(): GoogleCoreGoogleTvStreamerCoreEcosystemManager
{
    return new GoogleCoreGoogleTvStreamerCoreEcosystemManager();
}
