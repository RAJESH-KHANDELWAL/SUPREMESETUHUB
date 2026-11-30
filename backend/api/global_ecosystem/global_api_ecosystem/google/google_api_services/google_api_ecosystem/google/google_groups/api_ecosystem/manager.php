<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleGroupsManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_groups");
    }
}

function google_google_groups_api_manager(): GoogleApiGoogleGroupsManager
{
    return new GoogleApiGoogleGroupsManager();
}
