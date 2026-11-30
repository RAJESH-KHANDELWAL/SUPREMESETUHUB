<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleChatManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_chat");
    }
}

function google_google_chat_core_manager(): GoogleCoreGoogleChatManager
{
    return new GoogleCoreGoogleChatManager();
}
