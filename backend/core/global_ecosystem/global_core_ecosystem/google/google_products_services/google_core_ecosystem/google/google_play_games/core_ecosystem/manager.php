<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGooglePlayGamesManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_play_games");
    }
}

function google_google_play_games_core_manager(): GoogleCoreGooglePlayGamesManager
{
    return new GoogleCoreGooglePlayGamesManager();
}
