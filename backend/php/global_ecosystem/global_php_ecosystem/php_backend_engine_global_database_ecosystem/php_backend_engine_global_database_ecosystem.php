<?php
/**
 * Backend PHP global ecosystem module descriptor.
 *
 * Declares the php backend engine global database ecosystem module boundary.
 */
final class PhpBackendEngineGlobalDatabaseEcosystem
{
    public const NAME = 'php_backend_engine_global_database_ecosystem';
    public const LAYER = 'engine_global_database';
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
