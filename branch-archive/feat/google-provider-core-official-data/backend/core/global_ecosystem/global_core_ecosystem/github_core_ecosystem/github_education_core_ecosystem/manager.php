<?php
declare(strict_types=1);
/** Metadata-only interoperability facade for GitHub Education. */
final class GitHubEducationProductManager
{
    public const PRODUCT_SLUG = 'education';
    public const PRODUCT_NAME = 'GitHub Education';
    public const DOCS_URL = 'https://education.github.com/';
    public static function metadata(): array
    {
        return ['provider'=>'github','slug'=>self::PRODUCT_SLUG,'name'=>self::PRODUCT_NAME,'docs_url'=>self::DOCS_URL,'runtime_verified'=>false,'live_calls_enabled'=>false];
    }
}
