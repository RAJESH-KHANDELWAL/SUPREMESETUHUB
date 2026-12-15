<?php
declare(strict_types=1);
/** Metadata-only provider facade; no network calls are made. */
final class ProviderManager {
    public static function metadata(): array {
        return ['slug' => 'who_gho', 'name' => 'WHO Global Health Observatory OData API', 'docs' => 'https://www.who.int/data/gho/info/gho-odata-api', 'live_connection_verified' => false, 'requests_enabled' => false];
    }
}
