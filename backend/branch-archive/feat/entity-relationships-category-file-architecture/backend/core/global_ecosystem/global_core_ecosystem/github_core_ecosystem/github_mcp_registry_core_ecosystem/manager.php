<?php
declare(strict_types=1);
/** Metadata-only facade for GitHub MCP Registry. */
final class GitHubMcpRegistryProductManager
{
    public const PRODUCT_SLUG = 'mcp_registry';
    public const PRODUCT_NAME = 'GitHub MCP Registry';
    public const DOCS_URL = 'https://docs.github.com/en/copilot/concepts/customizations/mcp';
    public static function metadata(): array
    {
        return ['provider'=>'github','slug'=>self::PRODUCT_SLUG,'name'=>self::PRODUCT_NAME,'classification'=>'platform_service','docs_url'=>self::DOCS_URL,'runtime_verified'=>false,'live_calls_enabled'=>false];
    }
}
