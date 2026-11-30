<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleAuditManagerCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_audit_manager");
    }
}

function google_google_audit_manager_core_manager(): GoogleCoreGoogleAuditManagerCoreEcosystemManager
{
    return new GoogleCoreGoogleAuditManagerCoreEcosystemManager();
}
