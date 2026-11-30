<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleMainframeAssessmentToolCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_mainframe_assessment_tool");
    }
}

function google_google_mainframe_assessment_tool_api_manager(): GoogleApiGoogleMainframeAssessmentToolCoreEcosystemManager
{
    return new GoogleApiGoogleMainframeAssessmentToolCoreEcosystemManager();
}
