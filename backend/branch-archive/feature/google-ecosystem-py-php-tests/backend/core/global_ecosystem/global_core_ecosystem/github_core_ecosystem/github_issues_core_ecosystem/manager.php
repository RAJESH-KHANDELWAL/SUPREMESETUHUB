<?php
declare(strict_types=1);
/** Combined metadata facade for GitHub issues product and API family. */
final class GitHubIssuesCoreManagerPhp
{
    public const FAMILY = 'issues';
    public const PRODUCT_SLUG = 'issues';
    public static function metadata(): array
    {
        return ['provider'=>'github','family'=>self::FAMILY,'product_slug'=>self::PRODUCT_SLUG,'registered'=>true,'runtime_verified'=>false,'live_calls_enabled'=>false];
    }
}
