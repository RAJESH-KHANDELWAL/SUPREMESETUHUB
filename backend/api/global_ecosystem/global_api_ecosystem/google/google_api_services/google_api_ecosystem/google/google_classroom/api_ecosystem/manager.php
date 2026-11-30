<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleClassroomManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_classroom");
    }
}

function google_google_classroom_api_manager(): GoogleApiGoogleClassroomManager
{
    return new GoogleApiGoogleClassroomManager();
}
