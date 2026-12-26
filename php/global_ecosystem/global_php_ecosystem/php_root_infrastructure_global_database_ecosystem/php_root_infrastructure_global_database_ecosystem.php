<?php
/** Root infrastructure PHP ecosystem module descriptor. */
final class PhpRootInfrastructureGlobalDatabaseEcosystem
{
    public const NAME = 'php_root_infrastructure_global_database_ecosystem'; public const LAYER = 'infrastructure'; public const SCOPE = 'root'; public const LANGUAGE = 'php';
    public static function manifest(): array { return ['name'=>self::NAME,'layer'=>self::LAYER,'scope'=>self::SCOPE,'language'=>self::LANGUAGE,'directory'=>__DIR__,'entry_file'=>__FILE__,'ready'=>is_dir(__DIR__)]; }
}
