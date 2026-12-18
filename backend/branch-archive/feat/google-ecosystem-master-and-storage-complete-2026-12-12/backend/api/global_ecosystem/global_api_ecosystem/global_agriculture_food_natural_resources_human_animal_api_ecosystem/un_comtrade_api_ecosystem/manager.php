<?php
declare(strict_types=1);
/** Metadata-only provider facade; no network calls are made. */
final class ProviderManager {
    public static function metadata(): array {
        return ['slug' => 'un_comtrade', 'name' => 'UN Comtrade API', 'docs' => 'https://comtrade.un.org/en/api-docs', 'live_connection_verified' => false, 'requests_enabled' => false];
    }
}
