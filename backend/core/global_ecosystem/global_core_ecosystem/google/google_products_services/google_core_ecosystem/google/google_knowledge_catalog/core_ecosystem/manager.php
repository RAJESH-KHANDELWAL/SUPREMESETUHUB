<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleKnowledgeCatalogCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_knowledge_catalog");
    }
}

function google_google_knowledge_catalog_core_manager(): GoogleCoreGoogleKnowledgeCatalogCoreEcosystemManager
{
    return new GoogleCoreGoogleKnowledgeCatalogCoreEcosystemManager();
}
