<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleDataformCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_dataform");
    }
}

function google_google_dataform_core_manager(): GoogleCoreGoogleDataformCoreEcosystemManager
{
    return new GoogleCoreGoogleDataformCoreEcosystemManager();
}
