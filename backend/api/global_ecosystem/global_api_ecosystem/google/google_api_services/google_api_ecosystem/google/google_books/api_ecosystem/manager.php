<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleBooksManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_books");
    }
}

function google_google_books_api_manager(): GoogleApiGoogleBooksManager
{
    return new GoogleApiGoogleBooksManager();
}
