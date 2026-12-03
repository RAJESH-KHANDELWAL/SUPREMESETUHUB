<?php
declare(strict_types=1);
/** Metadata-only provider facade; no network requests. */
final class ProviderManager { public static function metadata(): array { return ['slug'=>'usda_fooddata_central','name'=>'USDA FoodData Central API','docs'=>'https://fdc.nal.usda.gov/api-guide/','status'=>'DOCUMENTED_NOT_RUNTIME_VERIFIED','live_connection_verified'=>false,'requests_enabled'=>false]; } }
