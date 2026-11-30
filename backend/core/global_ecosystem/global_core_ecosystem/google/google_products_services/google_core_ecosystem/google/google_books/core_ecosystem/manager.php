<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleBooksManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_books");
    }
}

function google_google_books_core_manager(): GoogleCoreGoogleBooksManager
{
    return new GoogleCoreGoogleBooksManager();
}
