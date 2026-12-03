<?php
declare(strict_types=1);
/** Metadata-only PHP facade for GitHub Issues API family. */
final class GitHubIssuesApiManagerPhp
{
    public const API_FAMILY = 'issues';
    public static function metadata(): array
    {
        return ['provider'=>'github','api_family'=>self::API_FAMILY,'catalogue_registered'=>true,'runtime_verified'=>false,'requests_enabled'=>false];
    }
}
