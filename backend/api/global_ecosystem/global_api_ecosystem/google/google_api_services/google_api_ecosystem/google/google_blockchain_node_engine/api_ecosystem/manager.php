<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleBlockchainNodeEngineCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_blockchain_node_engine");
    }
}

function google_google_blockchain_node_engine_api_manager(): GoogleApiGoogleBlockchainNodeEngineCoreEcosystemManager
{
    return new GoogleApiGoogleBlockchainNodeEngineCoreEcosystemManager();
}
