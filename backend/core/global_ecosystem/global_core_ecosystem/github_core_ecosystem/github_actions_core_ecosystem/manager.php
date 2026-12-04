<?php
declare(strict_types=1);
/** Combined metadata facade for GitHub actions product and API family. */
final class GitHubActionsCoreManagerPhp
{
    public const FAMILY = 'actions';
    public const PRODUCT_SLUG = 'actions';
    public static function metadata(): array
    {
        return ['provider'=>'github','family'=>self::FAMILY,'product_slug'=>self::PRODUCT_SLUG,'registered'=>true,'runtime_verified'=>false,'live_calls_enabled'=>false];
    }
}
