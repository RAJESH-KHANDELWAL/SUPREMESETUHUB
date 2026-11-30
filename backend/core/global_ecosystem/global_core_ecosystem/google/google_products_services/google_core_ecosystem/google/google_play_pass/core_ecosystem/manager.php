<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGooglePlayPassCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_play_pass");
    }
}

function google_google_play_pass_core_manager(): GoogleCoreGooglePlayPassCoreEcosystemManager
{
    return new GoogleCoreGooglePlayPassCoreEcosystemManager();
}
