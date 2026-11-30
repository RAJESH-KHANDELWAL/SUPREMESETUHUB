<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleTvCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_tv");
    }
}

function google_google_tv_core_manager(): GoogleCoreGoogleTvCoreEcosystemManager
{
    return new GoogleCoreGoogleTvCoreEcosystemManager();
}
