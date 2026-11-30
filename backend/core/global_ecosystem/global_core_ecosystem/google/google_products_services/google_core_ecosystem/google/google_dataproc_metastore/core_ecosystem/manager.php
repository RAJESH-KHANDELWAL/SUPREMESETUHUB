<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleDataprocMetastoreCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_dataproc_metastore");
    }
}

function google_google_dataproc_metastore_core_manager(): GoogleCoreGoogleDataprocMetastoreCoreEcosystemManager
{
    return new GoogleCoreGoogleDataprocMetastoreCoreEcosystemManager();
}
