<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleLensCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_lens");
    }
}

function google_google_lens_core_manager(): GoogleCoreGoogleLensCoreEcosystemManager
{
    return new GoogleCoreGoogleLensCoreEcosystemManager();
}
