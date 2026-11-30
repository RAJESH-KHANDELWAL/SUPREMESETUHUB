<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGooglePlayGamesManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_play_games");
    }
}

function google_google_play_games_api_manager(): GoogleApiGooglePlayGamesManager
{
    return new GoogleApiGooglePlayGamesManager();
}
