<?php
/** Root manager for NAMECHEAP Hosting Core ecosystem. */
final class HostingCoreEcosystemManager { public const PROVIDER_ID = 'namecheap'; public const STATUS = 'STRUCTURE_READY'; public static function status(): array { return ['provider_id' => self::PROVIDER_ID, 'status' => self::STATUS, 'live_connection_verified' => false]; } }
