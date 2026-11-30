<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiPubSubManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("pub_sub");
    }
}

function google_pub_sub_api_manager(): GoogleApiPubSubManager
{
    return new GoogleApiPubSubManager();
}
