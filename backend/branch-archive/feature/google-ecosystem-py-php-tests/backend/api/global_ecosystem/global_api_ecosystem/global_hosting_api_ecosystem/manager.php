<?php
/** Global Hosting API ecosystem manager. */
final class GlobalHostingApiEcosystemManager { public const ECOSYSTEM = 'global_hosting_api_ecosystem'; public const PROVIDER_PACKAGE_COUNT = 229; public static function modules(): array { return ["adapters","authentication","clients","endpoints","providers","rate_limits","schemas","webhooks"]; } }
