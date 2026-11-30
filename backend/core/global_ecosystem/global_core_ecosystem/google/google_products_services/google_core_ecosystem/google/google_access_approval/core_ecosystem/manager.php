<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleAccessApprovalCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_access_approval");
    }
}

function google_google_access_approval_core_manager(): GoogleCoreGoogleAccessApprovalCoreEcosystemManager
{
    return new GoogleCoreGoogleAccessApprovalCoreEcosystemManager();
}
