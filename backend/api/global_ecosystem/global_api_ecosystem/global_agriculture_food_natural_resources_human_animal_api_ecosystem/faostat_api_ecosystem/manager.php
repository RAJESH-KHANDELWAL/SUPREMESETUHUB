<?php
declare(strict_types=1);
/** Metadata-only PHP facade for FAOSTAT API. */
final class FaostatApiManager { public static function status(): array { return ['provider' => 'faostat', 'live_connection_verified' => false, 'requests_enabled' => false]; } }
