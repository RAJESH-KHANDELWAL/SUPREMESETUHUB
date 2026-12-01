<?php
declare(strict_types=1);
/** Metadata-only PHP facade for FAO WaPOR API v3. */
final class WaporApiManager { public static function status(): array { return ['provider' => 'wapor', 'live_connection_verified' => false, 'requests_enabled' => false]; } }
