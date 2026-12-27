<?php
/**
 * Backend PHP global ecosystem module descriptor.
 *
 * Declares the php backend global engine ecosystem module boundary.
 */
final class PhpBackendGlobalEngineEcosystem
{
    public const NAME = 'php_backend_global_engine_ecosystem';
    public const LAYER = 'global_engine';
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
