<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleAiStudioManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_ai_studio");
    }
}

function google_google_ai_studio_core_manager(): GoogleCoreGoogleAiStudioManager
{
    return new GoogleCoreGoogleAiStudioManager();
}
