<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleCertificateManagerCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_certificate_manager");
    }
}

function google_google_certificate_manager_core_manager(): GoogleCoreGoogleCertificateManagerCoreEcosystemManager
{
    return new GoogleCoreGoogleCertificateManagerCoreEcosystemManager();
}
