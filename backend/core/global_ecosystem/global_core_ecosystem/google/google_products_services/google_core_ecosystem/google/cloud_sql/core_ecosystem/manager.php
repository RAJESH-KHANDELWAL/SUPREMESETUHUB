<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreCloudSqlManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("cloud_sql");
    }
}

function google_cloud_sql_core_manager(): GoogleCoreCloudSqlManager
{
    return new GoogleCoreCloudSqlManager();
}
