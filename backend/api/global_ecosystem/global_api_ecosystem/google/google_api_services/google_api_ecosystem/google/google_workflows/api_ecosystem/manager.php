<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleWorkflowsCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_workflows");
    }
}

function google_google_workflows_api_manager(): GoogleApiGoogleWorkflowsCoreEcosystemManager
{
    return new GoogleApiGoogleWorkflowsCoreEcosystemManager();
}
