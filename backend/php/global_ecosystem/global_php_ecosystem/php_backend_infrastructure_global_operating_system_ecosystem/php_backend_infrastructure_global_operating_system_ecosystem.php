<?php
/** Backend infrastructure PHP ecosystem module descriptor. */
final class PhpBackendInfrastructureGlobalOperatingSystemEcosystem
{
    public const NAME = 'php_backend_infrastructure_global_operating_system_ecosystem';
    public const LAYER = 'infrastructure';
    public const SCOPE = 'backend';
    public const LANGUAGE = 'php';
    public static function manifest(): array { return ['name'=>self::NAME,'layer'=>self::LAYER,'scope'=>self::SCOPE,'language'=>self::LANGUAGE,'directory'=>__DIR__,'entry_file'=>__FILE__,'ready'=>is_dir(__DIR__)]; }
}
