<?php
declare(strict_types=1);
/** Metadata-only interoperability facade for GitHub Models. */
final class GitHubModelsProductManager
{
    public const PRODUCT_SLUG = 'models';
    public const PRODUCT_NAME = 'GitHub Models';
    public const DOCS_URL = 'https://docs.github.com/en/github-models';
    public static function metadata(): array
    {
        return ['provider'=>'github','slug'=>self::PRODUCT_SLUG,'name'=>self::PRODUCT_NAME,'docs_url'=>self::DOCS_URL,'runtime_verified'=>false,'live_calls_enabled'=>false];
    }
}
