<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleVpcServiceControlsCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_vpc_service_controls");
    }
}

function google_google_vpc_service_controls_api_manager(): GoogleApiGoogleVpcServiceControlsCoreEcosystemManager
{
    return new GoogleApiGoogleVpcServiceControlsCoreEcosystemManager();
}
