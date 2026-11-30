<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleDataprocMetastoreCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_dataproc_metastore");
    }
}

function google_google_dataproc_metastore_api_manager(): GoogleApiGoogleDataprocMetastoreCoreEcosystemManager
{
    return new GoogleApiGoogleDataprocMetastoreCoreEcosystemManager();
}
