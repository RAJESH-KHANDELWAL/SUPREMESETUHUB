<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleWorkflowsCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_workflows");
    }
}

function google_google_workflows_core_manager(): GoogleCoreGoogleWorkflowsCoreEcosystemManager
{
    return new GoogleCoreGoogleWorkflowsCoreEcosystemManager();
}
