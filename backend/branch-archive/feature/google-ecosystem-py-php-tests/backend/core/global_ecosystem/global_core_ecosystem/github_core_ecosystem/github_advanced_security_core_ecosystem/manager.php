<?php
declare(strict_types=1);
/** Metadata-only interoperability facade for GitHub Advanced Security. */
final class GitHubAdvancedSecurityProductManager
{
    public const PRODUCT_SLUG = 'advanced_security';
    public const PRODUCT_NAME = 'GitHub Advanced Security';
    public const DOCS_URL = 'https://docs.github.com/en/get-started/learning-about-github/about-github-advanced-security';
    public static function metadata(): array
    {
        return ['provider'=>'github','slug'=>self::PRODUCT_SLUG,'name'=>self::PRODUCT_NAME,'docs_url'=>self::DOCS_URL,'runtime_verified'=>false,'live_calls_enabled'=>false];
    }
}
