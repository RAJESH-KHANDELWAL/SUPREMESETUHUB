<?php
/** Root manager for BIGROCK Hosting Core ecosystem. */
final class HostingCoreEcosystemManager { public const PROVIDER_ID = 'bigrock'; public const STATUS = 'STRUCTURE_READY'; public static function status(): array { return ['provider_id' => self::PROVIDER_ID, 'status' => self::STATUS, 'live_connection_verified' => false]; } }
