<?php
declare(strict_types=1);
/** Metadata-only PHP facade for GitHub Issues Core. */
final class GitHubIssuesCoreManagerPhp
{
    public const FAMILY = 'issues';
    public static function metadata(): array
    {
        return ['provider'=>'github','family'=>self::FAMILY,'registered'=>true,'runtime_verified'=>false,'live_calls_enabled'=>false];
    }
}
