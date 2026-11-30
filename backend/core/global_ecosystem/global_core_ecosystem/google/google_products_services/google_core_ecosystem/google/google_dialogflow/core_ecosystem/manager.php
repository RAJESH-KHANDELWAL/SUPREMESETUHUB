<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleDialogflowManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_dialogflow");
    }
}

function google_google_dialogflow_core_manager(): GoogleCoreGoogleDialogflowManager
{
    return new GoogleCoreGoogleDialogflowManager();
}
