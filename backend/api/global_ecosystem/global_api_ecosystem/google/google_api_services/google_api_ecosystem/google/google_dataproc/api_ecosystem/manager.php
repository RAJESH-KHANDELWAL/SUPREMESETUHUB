<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleDataprocManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_dataproc");
    }
}

function google_google_dataproc_api_manager(): GoogleApiGoogleDataprocManager
{
    return new GoogleApiGoogleDataprocManager();
}
