<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleDialogflowManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_dialogflow");
    }
}

function google_google_dialogflow_api_manager(): GoogleApiGoogleDialogflowManager
{
    return new GoogleApiGoogleDialogflowManager();
}
