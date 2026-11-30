<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleTagManagerManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_tag_manager");
    }
}

function google_google_tag_manager_api_manager(): GoogleApiGoogleTagManagerManager
{
    return new GoogleApiGoogleTagManagerManager();
}
