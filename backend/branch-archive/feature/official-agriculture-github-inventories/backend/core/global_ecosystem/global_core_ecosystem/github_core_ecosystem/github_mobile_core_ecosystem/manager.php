<?php
declare(strict_types=1);
/** Metadata-only interoperability facade for GitHub Mobile. */
final class GitHubMobileProductManager
{
    public const PRODUCT_SLUG = 'mobile';
    public const PRODUCT_NAME = 'GitHub Mobile';
    public const DOCS_URL = 'https://docs.github.com/en/get-started/using-github/github-mobile';
    public static function metadata(): array
    {
        return ['provider'=>'github','slug'=>self::PRODUCT_SLUG,'name'=>self::PRODUCT_NAME,'docs_url'=>self::DOCS_URL,'runtime_verified'=>false,'live_calls_enabled'=>false];
    }
}
