<?php
declare(strict_types=1);
/** Metadata-only interoperability facade for GitHub Enterprise Server. */
final class GitHubEnterpriseServerProductManager
{
    public const PRODUCT_SLUG = 'enterprise_server';
    public const PRODUCT_NAME = 'GitHub Enterprise Server';
    public const DOCS_URL = 'https://docs.github.com/en/enterprise-server';
    public static function metadata(): array
    {
        return ['provider'=>'github','slug'=>self::PRODUCT_SLUG,'name'=>self::PRODUCT_NAME,'docs_url'=>self::DOCS_URL,'runtime_verified'=>false,'live_calls_enabled'=>false];
    }
}
