<?php
declare(strict_types=1);
/** Metadata-only PHP facade for GitHub Organizations API family. */
final class GitHubOrganizationsApiManagerPhp
{
    public const API_FAMILY = 'organizations';
    public static function metadata(): array
    {
        return ['provider'=>'github','api_family'=>self::API_FAMILY,'catalogue_registered'=>true,'runtime_verified'=>false,'requests_enabled'=>false];
    }
}
