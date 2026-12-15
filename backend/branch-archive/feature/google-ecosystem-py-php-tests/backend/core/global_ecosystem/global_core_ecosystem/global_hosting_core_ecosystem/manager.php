<?php
/** Global Hosting Core ecosystem manager. */
final class GlobalHostingCoreEcosystemManager { public const ECOSYSTEM = 'global_hosting_core_ecosystem'; public const PROVIDER_PACKAGE_COUNT = 222; public static function modules(): array { return ["authentication","capabilities","docs","events","lifecycle","models","schemas","security","services","tests"]; } }
