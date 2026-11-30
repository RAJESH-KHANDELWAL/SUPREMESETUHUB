<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleKnowledgeCatalogCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_knowledge_catalog");
    }
}

function google_google_knowledge_catalog_api_manager(): GoogleApiGoogleKnowledgeCatalogCoreEcosystemManager
{
    return new GoogleApiGoogleKnowledgeCatalogCoreEcosystemManager();
}
