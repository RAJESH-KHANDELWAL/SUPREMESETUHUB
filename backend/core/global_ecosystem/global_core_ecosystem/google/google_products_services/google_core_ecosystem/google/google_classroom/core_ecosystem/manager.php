<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleClassroomManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_classroom");
    }
}

function google_google_classroom_core_manager(): GoogleCoreGoogleClassroomManager
{
    return new GoogleCoreGoogleClassroomManager();
}
