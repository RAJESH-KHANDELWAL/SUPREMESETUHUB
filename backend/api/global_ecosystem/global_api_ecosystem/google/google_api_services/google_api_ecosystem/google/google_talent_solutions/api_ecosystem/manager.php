<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleTalentSolutionsCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_talent_solutions");
    }
}

function google_google_talent_solutions_api_manager(): GoogleApiGoogleTalentSolutionsCoreEcosystemManager
{
    return new GoogleApiGoogleTalentSolutionsCoreEcosystemManager();
}
