<?php
declare(strict_types=1);
/** Metadata-only provider facade; no network calls are made. */
final class ProviderManager {
    public static function metadata(): array {
        return ['slug' => 'oecd_sdmx', 'name' => 'OECD Data API (SDMX)', 'docs' => 'https://www.oecd.org/en/data/insights/data-explainers/2024/09/api.html', 'live_connection_verified' => false, 'requests_enabled' => false];
    }
}
