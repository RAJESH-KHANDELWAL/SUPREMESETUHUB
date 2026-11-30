<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleMainframeAssessmentToolCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_mainframe_assessment_tool");
    }
}

function google_google_mainframe_assessment_tool_core_manager(): GoogleCoreGoogleMainframeAssessmentToolCoreEcosystemManager
{
    return new GoogleCoreGoogleMainframeAssessmentToolCoreEcosystemManager();
}
