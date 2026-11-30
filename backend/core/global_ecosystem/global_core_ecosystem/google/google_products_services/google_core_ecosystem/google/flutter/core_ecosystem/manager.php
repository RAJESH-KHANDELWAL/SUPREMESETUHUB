<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleFlutterCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("flutter");
    }
}

function google_flutter_core_manager(): GoogleCoreGoogleFlutterCoreEcosystemManager
{
    return new GoogleCoreGoogleFlutterCoreEcosystemManager();
}
