<?php
declare(strict_types=1);
/** Metadata-only interoperability facade for GitHub Discussions. */
final class GitHubDiscussionsProductManager
{
    public const PRODUCT_SLUG = 'discussions';
    public const PRODUCT_NAME = 'GitHub Discussions';
    public const DOCS_URL = 'https://docs.github.com/en/discussions';
    public static function metadata(): array
    {
        return ['provider'=>'github','slug'=>self::PRODUCT_SLUG,'name'=>self::PRODUCT_NAME,'docs_url'=>self::DOCS_URL,'runtime_verified'=>false,'live_calls_enabled'=>false];
    }
}
