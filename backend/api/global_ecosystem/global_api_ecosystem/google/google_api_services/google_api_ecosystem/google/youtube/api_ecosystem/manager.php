<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiYoutubeManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("youtube");
    }
}

function google_youtube_api_manager(): GoogleApiYoutubeManager
{
    return new GoogleApiYoutubeManager();
}
