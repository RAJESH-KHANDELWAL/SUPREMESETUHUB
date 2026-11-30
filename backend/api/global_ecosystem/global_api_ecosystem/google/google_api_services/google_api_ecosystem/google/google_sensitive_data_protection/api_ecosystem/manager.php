<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleSensitiveDataProtectionCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_sensitive_data_protection");
    }
}

function google_google_sensitive_data_protection_api_manager(): GoogleApiGoogleSensitiveDataProtectionCoreEcosystemManager
{
    return new GoogleApiGoogleSensitiveDataProtectionCoreEcosystemManager();
}
