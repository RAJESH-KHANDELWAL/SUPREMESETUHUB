<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreYoutubeManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("youtube");
    }
}

function google_youtube_core_manager(): GoogleCoreYoutubeManager
{
    return new GoogleCoreYoutubeManager();
}
