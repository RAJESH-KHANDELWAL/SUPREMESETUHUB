<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreBigqueryManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("bigquery");
    }
}

function google_bigquery_core_manager(): GoogleCoreBigqueryManager
{
    return new GoogleCoreBigqueryManager();
}
