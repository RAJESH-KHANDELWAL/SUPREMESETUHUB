<?php
/**
 * Backend foundation PHP ecosystem module descriptor.
 *
 * Mirrors the corresponding Root PHP module boundary while keeping
 * backend execution and ownership explicit.
 */
final class PhpBackendFoundationGlobalOperatingSystemEcosystem
{
    public const NAME = 'php_backend_foundation_global_operating_system_ecosystem';
    public const LAYER = 'foundation';
    public const SCOPE = 'backend';
    public const LANGUAGE = 'php';

    public static function manifest(): array
    {
        return [
            'name' => self::NAME,
            'layer' => self::LAYER,
            'scope' => self::SCOPE,
            'language' => self::LANGUAGE,
            'directory' => __DIR__,
            'entry_file' => __FILE__,
            'ready' => is_dir(__DIR__),
        ];
    }
}
