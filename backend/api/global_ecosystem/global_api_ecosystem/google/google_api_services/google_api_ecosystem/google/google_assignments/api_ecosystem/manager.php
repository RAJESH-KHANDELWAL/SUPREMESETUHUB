<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleAssignmentsManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_assignments");
    }
}

function google_google_assignments_api_manager(): GoogleApiGoogleAssignmentsManager
{
    return new GoogleApiGoogleAssignmentsManager();
}
