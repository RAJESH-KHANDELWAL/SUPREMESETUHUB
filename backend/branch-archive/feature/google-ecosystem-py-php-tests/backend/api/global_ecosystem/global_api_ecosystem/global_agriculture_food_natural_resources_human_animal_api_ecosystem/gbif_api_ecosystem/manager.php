<?php
declare(strict_types=1);
/** Metadata-only provider facade; no network calls are made. */
final class ProviderManager {
    public static function metadata(): array {
        return ['slug' => 'gbif', 'name' => 'GBIF REST API', 'docs' => 'https://techdocs.gbif.org/en/openapi/', 'live_connection_verified' => false, 'requests_enabled' => false];
    }
}
