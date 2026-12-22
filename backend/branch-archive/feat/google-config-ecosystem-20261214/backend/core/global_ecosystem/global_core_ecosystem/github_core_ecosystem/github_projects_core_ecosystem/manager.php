<?php
declare(strict_types=1);
/** Metadata-only interoperability facade for GitHub Projects. */
final class GitHubProjectsProductManager
{
    public const PRODUCT_SLUG = 'projects';
    public const PRODUCT_NAME = 'GitHub Projects';
    public const DOCS_URL = 'https://docs.github.com/en/issues/planning-and-tracking-with-projects';
    public static function metadata(): array
    {
        return ['provider'=>'github','slug'=>self::PRODUCT_SLUG,'name'=>self::PRODUCT_NAME,'docs_url'=>self::DOCS_URL,'runtime_verified'=>false,'live_calls_enabled'=>false];
    }
}
