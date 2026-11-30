<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleSpeechManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_speech");
    }
}

function google_google_speech_core_manager(): GoogleCoreGoogleSpeechManager
{
    return new GoogleCoreGoogleSpeechManager();
}
