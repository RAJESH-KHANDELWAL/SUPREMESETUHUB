<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleDataprocManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_dataproc");
    }
}

function google_google_dataproc_core_manager(): GoogleCoreGoogleDataprocManager
{
    return new GoogleCoreGoogleDataprocManager();
}
