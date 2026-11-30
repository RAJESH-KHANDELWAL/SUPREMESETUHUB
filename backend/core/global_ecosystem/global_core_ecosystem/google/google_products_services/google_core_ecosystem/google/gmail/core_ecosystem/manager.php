<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGmailManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("gmail");
    }
}

function google_gmail_core_manager(): GoogleCoreGmailManager
{
    return new GoogleCoreGmailManager();
}
