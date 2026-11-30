<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleAppDesignCenterCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_app_design_center");
    }
}

function google_google_app_design_center_core_manager(): GoogleCoreGoogleAppDesignCenterCoreEcosystemManager
{
    return new GoogleCoreGoogleAppDesignCenterCoreEcosystemManager();
}
