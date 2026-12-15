<?php
declare(strict_types=1);
/** Metadata-only interoperability facade for GitHub Code Security. */
final class GitHubCodeSecurityProductManager
{
    public const PRODUCT_SLUG = 'code_security';
    public const PRODUCT_NAME = 'GitHub Code Security';
    public const DOCS_URL = 'https://docs.github.com/en/code-security';
    public static function metadata(): array
    {
        return ['provider'=>'github','slug'=>self::PRODUCT_SLUG,'name'=>self::PRODUCT_NAME,'docs_url'=>self::DOCS_URL,'runtime_verified'=>false,'live_calls_enabled'=>false];
    }
}
