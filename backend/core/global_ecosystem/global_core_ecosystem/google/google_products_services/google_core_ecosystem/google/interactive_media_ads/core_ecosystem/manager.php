<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleInteractiveMediaAdsCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("interactive_media_ads");
    }
}

function google_interactive_media_ads_core_manager(): GoogleCoreGoogleInteractiveMediaAdsCoreEcosystemManager
{
    return new GoogleCoreGoogleInteractiveMediaAdsCoreEcosystemManager();
}
