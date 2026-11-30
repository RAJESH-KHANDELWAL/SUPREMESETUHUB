<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleOrchestrationPipelinesCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_orchestration_pipelines");
    }
}

function google_google_orchestration_pipelines_api_manager(): GoogleApiGoogleOrchestrationPipelinesCoreEcosystemManager
{
    return new GoogleApiGoogleOrchestrationPipelinesCoreEcosystemManager();
}
