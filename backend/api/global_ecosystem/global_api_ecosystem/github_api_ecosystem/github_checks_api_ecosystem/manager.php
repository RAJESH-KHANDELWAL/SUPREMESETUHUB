<?php
declare(strict_types=1);
/** Metadata-only PHP facade for GitHub Checks API family. */
final class GitHubChecksApiManagerPhp
{
    public const API_FAMILY = 'checks';
    public static function metadata(): array
    {
        return ['provider'=>'github','api_family'=>self::API_FAMILY,'catalogue_registered'=>true,'runtime_verified'=>false,'requests_enabled'=>false];
    }
}
