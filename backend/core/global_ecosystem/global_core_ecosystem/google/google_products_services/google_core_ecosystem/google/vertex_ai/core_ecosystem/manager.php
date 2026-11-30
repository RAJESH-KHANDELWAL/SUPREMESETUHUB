<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreVertexAiManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("vertex_ai");
    }
}

function google_vertex_ai_core_manager(): GoogleCoreVertexAiManager
{
    return new GoogleCoreVertexAiManager();
}
