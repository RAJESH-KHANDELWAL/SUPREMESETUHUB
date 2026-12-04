<?php
/** Root manager for WORDPRESS COM Hosting Core ecosystem. */
final class HostingCoreEcosystemManager { public const PROVIDER_ID = 'wordpress_com'; public const STATUS = 'STRUCTURE_READY'; public static function status(): array { return ['provider_id' => self::PROVIDER_ID, 'status' => self::STATUS, 'live_connection_verified' => false]; } }
