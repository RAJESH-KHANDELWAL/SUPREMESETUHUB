<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleSensitiveDataProtectionCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_sensitive_data_protection");
    }
}

function google_google_sensitive_data_protection_core_manager(): GoogleCoreGoogleSensitiveDataProtectionCoreEcosystemManager
{
    return new GoogleCoreGoogleSensitiveDataProtectionCoreEcosystemManager();
}
