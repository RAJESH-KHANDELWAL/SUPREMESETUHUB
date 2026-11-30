<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleNaturalLanguageManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_natural_language");
    }
}

function google_google_natural_language_core_manager(): GoogleCoreGoogleNaturalLanguageManager
{
    return new GoogleCoreGoogleNaturalLanguageManager();
}
