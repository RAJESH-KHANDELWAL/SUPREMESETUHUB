<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleTextToSpeechManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_text_to_speech");
    }
}

function google_google_text_to_speech_core_manager(): GoogleCoreGoogleTextToSpeechManager
{
    return new GoogleCoreGoogleTextToSpeechManager();
}
