<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleArtAndCultureManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_art_and_culture");
    }
}

function google_google_art_and_culture_core_manager(): GoogleCoreGoogleArtAndCultureManager
{
    return new GoogleCoreGoogleArtAndCultureManager();
}
