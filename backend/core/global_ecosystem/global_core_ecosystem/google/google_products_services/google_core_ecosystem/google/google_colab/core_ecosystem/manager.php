<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleColabManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_colab");
    }
}

function google_google_colab_core_manager(): GoogleCoreGoogleColabManager
{
    return new GoogleCoreGoogleColabManager();
}
