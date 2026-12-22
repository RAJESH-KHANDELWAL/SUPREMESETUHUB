<?php
declare(strict_types=1);
/** Metadata-only PHP facade for GitHub Pull Requests Core. */
final class GitHubPullRequestsCoreManagerPhp
{
    public const FAMILY = 'pull_requests';
    public static function metadata(): array
    {
        return ['provider'=>'github','family'=>self::FAMILY,'registered'=>true,'runtime_verified'=>false,'live_calls_enabled'=>false];
    }
}
