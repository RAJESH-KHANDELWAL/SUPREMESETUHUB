<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleVertexAiSearchManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_vertex_ai_search");
    }
}

function google_google_vertex_ai_search_core_manager(): GoogleCoreGoogleVertexAiSearchManager
{
    return new GoogleCoreGoogleVertexAiSearchManager();
}
