<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGooglePlayProtectCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_play_protect");
    }
}

function google_google_play_protect_core_manager(): GoogleCoreGooglePlayProtectCoreEcosystemManager
{
    return new GoogleCoreGooglePlayProtectCoreEcosystemManager();
}
