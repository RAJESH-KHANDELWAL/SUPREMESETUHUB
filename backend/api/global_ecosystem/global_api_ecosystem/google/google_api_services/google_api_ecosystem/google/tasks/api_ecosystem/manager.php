<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiTasksManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("tasks");
    }
}

function google_tasks_api_manager(): GoogleApiTasksManager
{
    return new GoogleApiTasksManager();
}
