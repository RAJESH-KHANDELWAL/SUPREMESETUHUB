<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleAccessApprovalCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_access_approval");
    }
}

function google_google_access_approval_api_manager(): GoogleApiGoogleAccessApprovalCoreEcosystemManager
{
    return new GoogleApiGoogleAccessApprovalCoreEcosystemManager();
}
