<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiVertexAiManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("vertex_ai");
    }
}

function google_vertex_ai_api_manager(): GoogleApiVertexAiManager
{
    return new GoogleApiVertexAiManager();
}
