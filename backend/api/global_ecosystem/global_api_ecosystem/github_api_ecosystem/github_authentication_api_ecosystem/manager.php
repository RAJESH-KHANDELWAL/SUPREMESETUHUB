<?php
declare(strict_types=1);
/** Metadata-only PHP facade for GitHub Authentication API family. */
final class GitHubAuthenticationApiManagerPhp
{
    public const API_FAMILY = 'authentication';
    public static function metadata(): array
    {
        return ['provider'=>'github','api_family'=>self::API_FAMILY,'catalogue_registered'=>true,'runtime_verified'=>false,'requests_enabled'=>false];
    }
}
