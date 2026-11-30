<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleFinanceCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_finance");
    }
}

function google_google_finance_api_manager(): GoogleApiGoogleFinanceCoreEcosystemManager
{
    return new GoogleApiGoogleFinanceCoreEcosystemManager();
}
