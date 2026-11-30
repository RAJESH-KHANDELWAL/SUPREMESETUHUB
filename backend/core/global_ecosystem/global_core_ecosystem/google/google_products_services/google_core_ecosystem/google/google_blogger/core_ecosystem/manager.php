<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleBloggerManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_blogger");
    }
}

function google_google_blogger_core_manager(): GoogleCoreGoogleBloggerManager
{
    return new GoogleCoreGoogleBloggerManager();
}
