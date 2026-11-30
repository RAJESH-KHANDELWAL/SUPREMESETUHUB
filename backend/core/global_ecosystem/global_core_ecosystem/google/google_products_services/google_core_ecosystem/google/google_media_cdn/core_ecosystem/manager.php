<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleMediaCdnCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_media_cdn");
    }
}

function google_google_media_cdn_core_manager(): GoogleCoreGoogleMediaCdnCoreEcosystemManager
{
    return new GoogleCoreGoogleMediaCdnCoreEcosystemManager();
}
