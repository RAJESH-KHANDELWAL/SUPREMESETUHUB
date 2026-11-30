<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleYoutubeKidsCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("youtube_kids");
    }
}

function google_youtube_kids_api_manager(): GoogleApiGoogleYoutubeKidsCoreEcosystemManager
{
    return new GoogleApiGoogleYoutubeKidsCoreEcosystemManager();
}
