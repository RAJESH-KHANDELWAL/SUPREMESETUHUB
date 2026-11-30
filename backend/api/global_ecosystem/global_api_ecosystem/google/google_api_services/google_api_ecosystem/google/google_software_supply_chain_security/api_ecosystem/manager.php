<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleSoftwareSupplyChainSecurityCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_software_supply_chain_security");
    }
}

function google_google_software_supply_chain_security_api_manager(): GoogleApiGoogleSoftwareSupplyChainSecurityCoreEcosystemManager
{
    return new GoogleApiGoogleSoftwareSupplyChainSecurityCoreEcosystemManager();
}
