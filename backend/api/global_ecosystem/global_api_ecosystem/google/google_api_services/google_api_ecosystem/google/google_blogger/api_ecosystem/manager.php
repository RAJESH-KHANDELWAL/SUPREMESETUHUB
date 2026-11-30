<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleBloggerManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_blogger");
    }
}

function google_google_blogger_api_manager(): GoogleApiGoogleBloggerManager
{
    return new GoogleApiGoogleBloggerManager();
}
