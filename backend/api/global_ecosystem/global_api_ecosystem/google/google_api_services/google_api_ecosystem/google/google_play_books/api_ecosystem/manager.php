<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGooglePlayBooksManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_play_books");
    }
}

function google_google_play_books_api_manager(): GoogleApiGooglePlayBooksManager
{
    return new GoogleApiGooglePlayBooksManager();
}
