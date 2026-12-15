<?php
declare(strict_types=1);
/** Metadata-only interoperability facade for GitHub Secret Protection. */
final class GitHubSecretProtectionProductManager
{
    public const PRODUCT_SLUG = 'secret_protection';
    public const PRODUCT_NAME = 'GitHub Secret Protection';
    public const DOCS_URL = 'https://docs.github.com/en/code-security/secret-scanning';
    public static function metadata(): array
    {
        return ['provider'=>'github','slug'=>self::PRODUCT_SLUG,'name'=>self::PRODUCT_NAME,'docs_url'=>self::DOCS_URL,'runtime_verified'=>false,'live_calls_enabled'=>false];
    }
}
