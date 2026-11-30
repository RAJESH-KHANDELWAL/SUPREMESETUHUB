<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleTalentSolutionsCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_talent_solutions");
    }
}

function google_google_talent_solutions_core_manager(): GoogleCoreGoogleTalentSolutionsCoreEcosystemManager
{
    return new GoogleCoreGoogleTalentSolutionsCoreEcosystemManager();
}
