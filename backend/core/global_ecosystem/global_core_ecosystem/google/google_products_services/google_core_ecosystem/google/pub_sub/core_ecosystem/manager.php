<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCorePubSubManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("pub_sub");
    }
}

function google_pub_sub_core_manager(): GoogleCorePubSubManager
{
    return new GoogleCorePubSubManager();
}
