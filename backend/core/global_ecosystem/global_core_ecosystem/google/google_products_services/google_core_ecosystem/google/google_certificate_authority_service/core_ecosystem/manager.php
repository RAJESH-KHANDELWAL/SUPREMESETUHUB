<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleCertificateAuthorityServiceCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_certificate_authority_service");
    }
}

function google_google_certificate_authority_service_core_manager(): GoogleCoreGoogleCertificateAuthorityServiceCoreEcosystemManager
{
    return new GoogleCoreGoogleCertificateAuthorityServiceCoreEcosystemManager();
}
