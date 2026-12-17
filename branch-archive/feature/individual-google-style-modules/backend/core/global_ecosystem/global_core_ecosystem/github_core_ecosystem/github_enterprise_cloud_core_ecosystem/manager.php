<?php
declare(strict_types=1);
/** Metadata-only interoperability facade for GitHub Enterprise Cloud. */
final class GitHubEnterpriseCloudProductManager
{
    public const PRODUCT_SLUG = 'enterprise_cloud';
    public const PRODUCT_NAME = 'GitHub Enterprise Cloud';
    public const DOCS_URL = 'https://docs.github.com/en/enterprise-cloud';
    public static function metadata(): array
    {
        return ['provider'=>'github','slug'=>self::PRODUCT_SLUG,'name'=>self::PRODUCT_NAME,'docs_url'=>self::DOCS_URL,'runtime_verified'=>false,'live_calls_enabled'=>false];
    }
}
