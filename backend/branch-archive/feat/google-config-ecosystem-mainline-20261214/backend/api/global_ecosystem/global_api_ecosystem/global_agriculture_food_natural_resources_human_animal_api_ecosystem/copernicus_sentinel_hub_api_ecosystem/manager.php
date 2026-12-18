<?php
declare(strict_types=1);
/** Metadata-only PHP facade for Copernicus Data Space / Sentinel Hub APIs. */
final class CopernicusSentinelHubApiManager { public static function status(): array { return ['provider' => 'copernicus_sentinel_hub', 'live_connection_verified' => false, 'requests_enabled' => false]; } }
