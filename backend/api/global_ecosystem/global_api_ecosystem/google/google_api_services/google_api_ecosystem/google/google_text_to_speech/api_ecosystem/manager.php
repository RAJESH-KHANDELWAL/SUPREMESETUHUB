<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleTextToSpeechManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_text_to_speech");
    }
}

function google_google_text_to_speech_api_manager(): GoogleApiGoogleTextToSpeechManager
{
    return new GoogleApiGoogleTextToSpeechManager();
}
