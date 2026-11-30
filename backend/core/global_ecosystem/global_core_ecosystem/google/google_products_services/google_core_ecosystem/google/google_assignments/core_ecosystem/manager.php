<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleAssignmentsManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_assignments");
    }
}

function google_google_assignments_core_manager(): GoogleCoreGoogleAssignmentsManager
{
    return new GoogleCoreGoogleAssignmentsManager();
}
