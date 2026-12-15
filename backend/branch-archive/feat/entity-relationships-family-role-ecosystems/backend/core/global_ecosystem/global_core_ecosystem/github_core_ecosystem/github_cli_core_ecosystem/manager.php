<?php
declare(strict_types=1);
/** Metadata-only interoperability facade for GitHub CLI. */
final class GitHubCliProductManager
{
    public const PRODUCT_SLUG = 'cli';
    public const PRODUCT_NAME = 'GitHub CLI';
    public const DOCS_URL = 'https://cli.github.com/manual/';
    public static function metadata(): array
    {
        return ['provider'=>'github','slug'=>self::PRODUCT_SLUG,'name'=>self::PRODUCT_NAME,'docs_url'=>self::DOCS_URL,'runtime_verified'=>false,'live_calls_enabled'=>false];
    }
}
