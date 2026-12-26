<?php
/**
 * Root foundation PHP ecosystem module descriptor.
 * This file exposes the module identity and its repository location.
 */
final class PhpRootFoundationGlobalAndroidEcosystem
{
    public const NAME = 'php_root_foundation_global_android_ecosystem';
    public const LAYER = 'foundation';
    public const SCOPE = 'root';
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
