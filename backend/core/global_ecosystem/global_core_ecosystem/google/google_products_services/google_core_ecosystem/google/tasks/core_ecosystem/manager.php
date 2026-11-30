<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreTasksManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("tasks");
    }
}

function google_tasks_core_manager(): GoogleCoreTasksManager
{
    return new GoogleCoreTasksManager();
}
