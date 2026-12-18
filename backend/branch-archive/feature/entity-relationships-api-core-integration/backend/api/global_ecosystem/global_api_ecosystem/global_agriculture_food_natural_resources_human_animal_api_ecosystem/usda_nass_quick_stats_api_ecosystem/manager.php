<?php
declare(strict_types=1);
/** Metadata-only provider facade; no network requests. */
final class ProviderManager { public static function metadata(): array { return ['slug'=>'usda_nass_quick_stats','name'=>'USDA NASS Quick Stats API','docs'=>'https://www.nass.usda.gov/Quick_Stats/','status'=>'DOCUMENTED_NOT_RUNTIME_VERIFIED','live_connection_verified'=>false,'requests_enabled'=>false]; } }
