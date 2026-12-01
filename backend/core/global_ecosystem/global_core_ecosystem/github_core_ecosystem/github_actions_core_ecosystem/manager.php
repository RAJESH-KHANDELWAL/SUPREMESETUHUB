<?php
declare(strict_types=1);
/** Metadata-only PHP facade for GitHub Actions Core. */
final class GitHubActionsCoreManagerPhp
{
    public const FAMILY = 'actions';
    public static function metadata(): array
    {
        return ['provider'=>'github','family'=>self::FAMILY,'registered'=>true,'runtime_verified'=>false,'live_calls_enabled'=>false];
    }
}
