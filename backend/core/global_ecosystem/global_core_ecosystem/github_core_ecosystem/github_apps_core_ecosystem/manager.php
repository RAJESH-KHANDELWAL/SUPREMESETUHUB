<?php
declare(strict_types=1);
/** Combined metadata facade for GitHub apps product and API family. */
final class GitHubAppsCoreManagerPhp
{
    public const FAMILY = 'apps';
    public const PRODUCT_SLUG = 'apps';
    public static function metadata(): array
    {
        return ['provider'=>'github','family'=>self::FAMILY,'product_slug'=>self::PRODUCT_SLUG,'registered'=>true,'runtime_verified'=>false,'live_calls_enabled'=>false];
    }
}
