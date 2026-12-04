<?php
declare(strict_types=1);
/** Metadata-only interoperability facade for GitHub Packages. */
final class GitHubPackagesProductManager
{
    public const PRODUCT_SLUG = 'packages';
    public const PRODUCT_NAME = 'GitHub Packages';
    public const DOCS_URL = 'https://docs.github.com/en/packages';
    public static function metadata(): array
    {
        return ['provider'=>'github','slug'=>self::PRODUCT_SLUG,'name'=>self::PRODUCT_NAME,'docs_url'=>self::DOCS_URL,'runtime_verified'=>false,'live_calls_enabled'=>false];
    }
}
