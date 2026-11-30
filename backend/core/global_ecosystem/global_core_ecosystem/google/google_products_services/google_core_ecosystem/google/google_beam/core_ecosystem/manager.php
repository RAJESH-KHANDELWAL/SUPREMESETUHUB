<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleBeamCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_beam");
    }
}

function google_google_beam_core_manager(): GoogleCoreGoogleBeamCoreEcosystemManager
{
    return new GoogleCoreGoogleBeamCoreEcosystemManager();
}
