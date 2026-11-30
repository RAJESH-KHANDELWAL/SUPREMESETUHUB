<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGooglePodcastsManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_podcasts");
    }
}

function google_google_podcasts_api_manager(): GoogleApiGooglePodcastsManager
{
    return new GoogleApiGooglePodcastsManager();
}
