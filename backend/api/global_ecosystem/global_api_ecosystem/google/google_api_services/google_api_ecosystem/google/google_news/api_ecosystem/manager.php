<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleNewsManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_news");
    }
}

function google_google_news_api_manager(): GoogleApiGoogleNewsManager
{
    return new GoogleApiGoogleNewsManager();
}
