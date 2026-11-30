<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleNewsManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_news");
    }
}

function google_google_news_core_manager(): GoogleCoreGoogleNewsManager
{
    return new GoogleCoreGoogleNewsManager();
}
