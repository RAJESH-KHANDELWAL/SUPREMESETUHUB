<?php
declare(strict_types=1);
/** Metadata-only facade for GitHub Copilot Cloud Sandboxes. */
final class GitHubSandboxProductManager
{
    public const PRODUCT_SLUG = 'sandbox';
    public const PRODUCT_NAME = 'GitHub Copilot Cloud Sandboxes';
    public const DOCS_URL = 'https://docs.github.com/en/copilot/concepts/security-governance-and-network-settings/about-cloud-sandboxes';
    public static function metadata(): array
    {
        return ['provider'=>'github','slug'=>self::PRODUCT_SLUG,'name'=>self::PRODUCT_NAME,'classification'=>'product_feature','docs_url'=>self::DOCS_URL,'runtime_verified'=>false,'live_calls_enabled'=>false];
    }
}
