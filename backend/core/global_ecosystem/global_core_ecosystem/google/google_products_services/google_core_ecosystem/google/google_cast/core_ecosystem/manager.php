<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleCastCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_cast");
    }
}

function google_google_cast_core_manager(): GoogleCoreGoogleCastCoreEcosystemManager
{
    return new GoogleCoreGoogleCastCoreEcosystemManager();
}
