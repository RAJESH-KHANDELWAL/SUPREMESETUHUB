<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGooglePlayBooksManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_play_books");
    }
}

function google_google_play_books_core_manager(): GoogleCoreGooglePlayBooksManager
{
    return new GoogleCoreGooglePlayBooksManager();
}
