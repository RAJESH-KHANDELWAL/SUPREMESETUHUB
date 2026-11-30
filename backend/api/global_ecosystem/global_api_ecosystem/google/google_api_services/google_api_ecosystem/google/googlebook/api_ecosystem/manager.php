<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleGooglebookCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("googlebook");
    }
}

function google_googlebook_api_manager(): GoogleApiGoogleGooglebookCoreEcosystemManager
{
    return new GoogleApiGoogleGooglebookCoreEcosystemManager();
}
