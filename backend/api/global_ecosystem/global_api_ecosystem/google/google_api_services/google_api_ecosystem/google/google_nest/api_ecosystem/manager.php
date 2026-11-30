<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleNestManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_nest");
    }
}

function google_google_nest_api_manager(): GoogleApiGoogleNestManager
{
    return new GoogleApiGoogleNestManager();
}
