<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGooglePlayIntegrityManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_play_integrity");
    }
}

function google_google_play_integrity_api_manager(): GoogleApiGooglePlayIntegrityManager
{
    return new GoogleApiGooglePlayIntegrityManager();
}
