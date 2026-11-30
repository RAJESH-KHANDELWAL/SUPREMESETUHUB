<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGooglePlayCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_play");
    }
}

function google_google_play_core_manager(): GoogleCoreGooglePlayCoreEcosystemManager
{
    return new GoogleCoreGooglePlayCoreEcosystemManager();
}
