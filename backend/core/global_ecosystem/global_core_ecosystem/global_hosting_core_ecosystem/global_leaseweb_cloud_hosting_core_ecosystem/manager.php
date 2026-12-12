<?php
/** Root manager for LEASEWEB CLOUD Hosting Core ecosystem. */
final class HostingCoreEcosystemManager { public const PROVIDER_ID = 'global_leaseweb_cloud'; public const STATUS = 'STRUCTURE_READY'; public static function status(): array { return ['provider_id' => self::PROVIDER_ID, 'status' => self::STATUS, 'live_connection_verified' => false]; } }
