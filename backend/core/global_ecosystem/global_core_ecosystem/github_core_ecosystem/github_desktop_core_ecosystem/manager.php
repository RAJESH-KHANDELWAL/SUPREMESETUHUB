<?php
declare(strict_types=1);
/** Metadata-only interoperability facade for GitHub Desktop. */
final class GitHubDesktopProductManager
{
    public const PRODUCT_SLUG = 'desktop';
    public const PRODUCT_NAME = 'GitHub Desktop';
    public const DOCS_URL = 'https://docs.github.com/en/desktop';
    public static function metadata(): array
    {
        return ['provider'=>'github','slug'=>self::PRODUCT_SLUG,'name'=>self::PRODUCT_NAME,'docs_url'=>self::DOCS_URL,'runtime_verified'=>false,'live_calls_enabled'=>false];
    }
}
