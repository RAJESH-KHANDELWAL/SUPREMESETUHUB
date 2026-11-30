<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleEnterpriseKnowledgeGraphCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_enterprise_knowledge_graph");
    }
}

function google_google_enterprise_knowledge_graph_api_manager(): GoogleApiGoogleEnterpriseKnowledgeGraphCoreEcosystemManager
{
    return new GoogleApiGoogleEnterpriseKnowledgeGraphCoreEcosystemManager();
}
