<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleOrchestrationPipelinesCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_orchestration_pipelines");
    }
}

function google_google_orchestration_pipelines_core_manager(): GoogleCoreGoogleOrchestrationPipelinesCoreEcosystemManager
{
    return new GoogleCoreGoogleOrchestrationPipelinesCoreEcosystemManager();
}
