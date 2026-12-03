<?php
declare(strict_types=1);
/** Metadata-only interoperability facade for GitHub Sponsors. */
final class GitHubSponsorsProductManager
{
    public const PRODUCT_SLUG = 'sponsors';
    public const PRODUCT_NAME = 'GitHub Sponsors';
    public const DOCS_URL = 'https://docs.github.com/en/sponsors';
    public static function metadata(): array
    {
        return ['provider'=>'github','slug'=>self::PRODUCT_SLUG,'name'=>self::PRODUCT_NAME,'docs_url'=>self::DOCS_URL,'runtime_verified'=>false,'live_calls_enabled'=>false];
    }
}
