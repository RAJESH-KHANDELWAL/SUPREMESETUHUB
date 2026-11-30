<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiBigqueryManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("bigquery");
    }
}

function google_bigquery_api_manager(): GoogleApiBigqueryManager
{
    return new GoogleApiBigqueryManager();
}
