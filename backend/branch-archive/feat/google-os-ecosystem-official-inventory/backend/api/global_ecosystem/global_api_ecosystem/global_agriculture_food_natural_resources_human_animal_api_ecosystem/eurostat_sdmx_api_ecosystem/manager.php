<?php
declare(strict_types=1);
/** Metadata-only provider facade; no network requests. */
final class ProviderManager { public static function metadata(): array { return ['slug'=>'eurostat_sdmx','name'=>'Eurostat Data and SDMX APIs','docs'=>'https://ec.europa.eu/eurostat/en/web/user-guides/data-browser/api-data-access/api-introduction','status'=>'DOCUMENTED_NOT_RUNTIME_VERIFIED','live_connection_verified'=>false,'requests_enabled'=>false]; } }
