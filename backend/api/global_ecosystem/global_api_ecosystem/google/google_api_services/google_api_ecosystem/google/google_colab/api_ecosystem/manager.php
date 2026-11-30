<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleColabManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_colab");
    }
}

function google_google_colab_api_manager(): GoogleApiGoogleColabManager
{
    return new GoogleApiGoogleColabManager();
}
