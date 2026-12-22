<?php
declare(strict_types=1);
/** Metadata-only interoperability facade for GitHub Pages. */
final class GitHubPagesProductManager
{
    public const PRODUCT_SLUG = 'pages';
    public const PRODUCT_NAME = 'GitHub Pages';
    public const DOCS_URL = 'https://docs.github.com/en/pages';
    public static function metadata(): array
    {
        return ['provider'=>'github','slug'=>self::PRODUCT_SLUG,'name'=>self::PRODUCT_NAME,'docs_url'=>self::DOCS_URL,'runtime_verified'=>false,'live_calls_enabled'=>false];
    }
}
