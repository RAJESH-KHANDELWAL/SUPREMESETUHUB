<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleCertificateAuthorityServiceCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_certificate_authority_service");
    }
}

function google_google_certificate_authority_service_api_manager(): GoogleApiGoogleCertificateAuthorityServiceCoreEcosystemManager
{
    return new GoogleApiGoogleCertificateAuthorityServiceCoreEcosystemManager();
}
