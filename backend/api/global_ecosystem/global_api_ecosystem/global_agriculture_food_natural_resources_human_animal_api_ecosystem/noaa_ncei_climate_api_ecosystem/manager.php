<?php
declare(strict_types=1);
/** Metadata-only provider facade; no network requests. */
final class ProviderManager { public static function metadata(): array { return ['slug'=>'noaa_ncei_climate','name'=>'NOAA NCEI Climate Data Online API','docs'=>'https://www.ncei.noaa.gov/support/access-data-service-api-user-documentation','status'=>'DOCUMENTED_NOT_RUNTIME_VERIFIED','live_connection_verified'=>false,'requests_enabled'=>false]; } }
