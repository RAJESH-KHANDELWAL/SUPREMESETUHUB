<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleTrendsCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_trends");
    }
}

function google_google_trends_core_manager(): GoogleCoreGoogleTrendsCoreEcosystemManager
{
    return new GoogleCoreGoogleTrendsCoreEcosystemManager();
}
