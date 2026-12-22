<?php
declare(strict_types=1);
/** Metadata-only facade for GitHub Spark. */
final class GitHubSparkProductManager
{
    public const PRODUCT_SLUG = 'spark';
    public const PRODUCT_NAME = 'GitHub Spark';
    public const DOCS_URL = 'https://github.com/features/spark';
    public static function metadata(): array
    {
        return ['provider'=>'github','slug'=>self::PRODUCT_SLUG,'name'=>self::PRODUCT_NAME,'classification'=>'product','docs_url'=>self::DOCS_URL,'runtime_verified'=>false,'live_calls_enabled'=>false];
    }
}
