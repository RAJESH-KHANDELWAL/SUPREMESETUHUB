<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleDataflowManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_dataflow");
    }
}

function google_google_dataflow_core_manager(): GoogleCoreGoogleDataflowManager
{
    return new GoogleCoreGoogleDataflowManager();
}
