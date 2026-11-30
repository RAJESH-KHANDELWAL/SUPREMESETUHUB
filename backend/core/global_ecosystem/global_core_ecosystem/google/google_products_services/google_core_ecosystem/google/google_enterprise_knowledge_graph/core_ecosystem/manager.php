<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleEnterpriseKnowledgeGraphCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_enterprise_knowledge_graph");
    }
}

function google_google_enterprise_knowledge_graph_core_manager(): GoogleCoreGoogleEnterpriseKnowledgeGraphCoreEcosystemManager
{
    return new GoogleCoreGoogleEnterpriseKnowledgeGraphCoreEcosystemManager();
}
