<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleFinanceCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_finance");
    }
}

function google_google_finance_core_manager(): GoogleCoreGoogleFinanceCoreEcosystemManager
{
    return new GoogleCoreGoogleFinanceCoreEcosystemManager();
}
