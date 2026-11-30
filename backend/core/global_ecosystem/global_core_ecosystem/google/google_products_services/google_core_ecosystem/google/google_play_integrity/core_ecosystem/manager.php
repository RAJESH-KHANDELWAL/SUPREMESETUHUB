<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGooglePlayIntegrityManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_play_integrity");
    }
}

function google_google_play_integrity_core_manager(): GoogleCoreGooglePlayIntegrityManager
{
    return new GoogleCoreGooglePlayIntegrityManager();
}
