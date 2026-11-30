<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleBlockchainNodeEngineCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_blockchain_node_engine");
    }
}

function google_google_blockchain_node_engine_core_manager(): GoogleCoreGoogleBlockchainNodeEngineCoreEcosystemManager
{
    return new GoogleCoreGoogleBlockchainNodeEngineCoreEcosystemManager();
}
