<?php
/** Root manager for WEBHOSTINGPAD INDIA Hosting API ecosystem. */
final class HostingApiEcosystemManager { public const PROVIDER_ID = 'global_webhostingpad_india'; public const INTEGRATION_STATUS = 'STRUCTURE_READY'; public static function metadata(): array { return ['provider_id' => self::PROVIDER_ID, 'integration_status' => self::INTEGRATION_STATUS, 'live_connection_verified' => false]; } }
