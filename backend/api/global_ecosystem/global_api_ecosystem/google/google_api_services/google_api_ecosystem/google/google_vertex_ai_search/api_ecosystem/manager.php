<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleVertexAiSearchManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_vertex_ai_search");
    }
}

function google_google_vertex_ai_search_api_manager(): GoogleApiGoogleVertexAiSearchManager
{
    return new GoogleApiGoogleVertexAiSearchManager();
}
