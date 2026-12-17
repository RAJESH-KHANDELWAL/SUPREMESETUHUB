<?php
declare(strict_types=1);
/** Metadata-only PHP facade for NASA POWER API. */
final class NasaPowerApiManager { public static function status(): array { return ['provider' => 'nasa_power', 'live_connection_verified' => false, 'requests_enabled' => false]; } }
