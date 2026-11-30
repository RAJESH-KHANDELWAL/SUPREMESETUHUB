<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleCertificateManagerCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_certificate_manager");
    }
}

function google_google_certificate_manager_api_manager(): GoogleApiGoogleCertificateManagerCoreEcosystemManager
{
    return new GoogleApiGoogleCertificateManagerCoreEcosystemManager();
}
