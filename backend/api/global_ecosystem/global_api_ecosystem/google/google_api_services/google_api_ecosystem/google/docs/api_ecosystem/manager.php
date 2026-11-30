<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiDocsManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("docs");
    }
}

function google_docs_api_manager(): GoogleApiDocsManager
{
    return new GoogleApiDocsManager();
}
