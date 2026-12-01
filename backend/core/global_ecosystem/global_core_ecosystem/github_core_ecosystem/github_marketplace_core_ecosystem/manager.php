<?php
declare(strict_types=1);
/** Metadata-only facade for GitHub Marketplace. */
final class GitHubMarketplaceProductManager
{
    public const PRODUCT_SLUG = 'marketplace';
    public const PRODUCT_NAME = 'GitHub Marketplace';
    public const DOCS_URL = 'https://github.com/marketplace';
    public static function metadata(): array
    {
        return ['provider'=>'github','slug'=>self::PRODUCT_SLUG,'name'=>self::PRODUCT_NAME,'classification'=>'platform_service','docs_url'=>self::DOCS_URL,'runtime_verified'=>false,'live_calls_enabled'=>false];
    }
}
