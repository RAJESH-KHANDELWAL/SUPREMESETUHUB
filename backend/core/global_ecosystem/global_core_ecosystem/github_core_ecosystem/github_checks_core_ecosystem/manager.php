<?php
declare(strict_types=1);
/** Metadata-only PHP facade for GitHub Checks Core. */
final class GitHubChecksCoreManagerPhp
{
    public const FAMILY = 'checks';
    public static function metadata(): array
    {
        return ['provider'=>'github','family'=>self::FAMILY,'registered'=>true,'runtime_verified'=>false,'live_calls_enabled'=>false];
    }
}
