<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleVoiceManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_voice");
    }
}

function google_google_voice_core_manager(): GoogleCoreGoogleVoiceManager
{
    return new GoogleCoreGoogleVoiceManager();
}
