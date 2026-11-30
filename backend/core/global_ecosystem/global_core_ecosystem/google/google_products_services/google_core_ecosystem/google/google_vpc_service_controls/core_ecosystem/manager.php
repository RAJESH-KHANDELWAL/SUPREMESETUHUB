<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleVpcServiceControlsCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_vpc_service_controls");
    }
}

function google_google_vpc_service_controls_core_manager(): GoogleCoreGoogleVpcServiceControlsCoreEcosystemManager
{
    return new GoogleCoreGoogleVpcServiceControlsCoreEcosystemManager();
}
