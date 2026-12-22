<?php
declare(strict_types=1);
/** Metadata-only PHP facade for GitHub Pull Requests API family. */
final class GitHubPullRequestsApiManagerPhp
{
    public const API_FAMILY = 'pull_requests';
    public static function metadata(): array
    {
        return ['provider'=>'github','api_family'=>self::API_FAMILY,'catalogue_registered'=>true,'runtime_verified'=>false,'requests_enabled'=>false];
    }
}
