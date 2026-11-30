<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleCloudComposerManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_cloud_composer");
    }
}

function google_google_cloud_composer_api_manager(): GoogleApiGoogleCloudComposerManager
{
    return new GoogleApiGoogleCloudComposerManager();
}
