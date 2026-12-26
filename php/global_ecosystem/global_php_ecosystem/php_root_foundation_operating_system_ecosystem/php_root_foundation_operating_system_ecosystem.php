<?php
/** Root foundation PHP ecosystem module descriptor. */
final class PhpRootFoundationOperatingSystemEcosystem
{
    public const NAME = 'php_root_foundation_operating_system_ecosystem';
    public const LAYER = 'foundation';
    public const SCOPE = 'root';
    public const LANGUAGE = 'php';

    public static function manifest(): array
    {
        return ['name'=>self::NAME,'layer'=>self::LAYER,'scope'=>self::SCOPE,'language'=>self::LANGUAGE,'directory'=>__DIR__,'entry_file'=>__FILE__,'ready'=>is_dir(__DIR__)];
    }
}
