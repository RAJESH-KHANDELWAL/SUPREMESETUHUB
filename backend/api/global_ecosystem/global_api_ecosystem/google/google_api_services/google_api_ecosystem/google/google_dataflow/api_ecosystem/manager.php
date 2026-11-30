<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleDataflowManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_dataflow");
    }
}

function google_google_dataflow_api_manager(): GoogleApiGoogleDataflowManager
{
    return new GoogleApiGoogleDataflowManager();
}
