<?php
/**
 * Backend PHP ecosystem module descriptor for php_backend_infrastructure_ecosystem.
 */
final class PhpBackendInfrastructureEcosystem
{
    public const NAME = 'php_backend_infrastructure_ecosystem';
    public const LAYER = 'infrastructure';
    public const SCOPE = 'backend';
    public const LANGUAGE = 'php';
    public const GLOBAL = false;

    public static function manifest(): array
    {
        return [
            'name' => self::NAME,
            'layer' => self::LAYER,
            'scope' => self::SCOPE,
            'language' => self::LANGUAGE,
            'global' => self::GLOBAL,
            'directory' => __DIR__,
            'entry_file' => __FILE__,
            'ready' => is_file(__FILE__),
        ];
    }
}
