<?php
declare(strict_types=1);

/** Metadata-only PHP facade for the GitHub API Ecosystem. */
final class GitHubApiEcosystemManager
{
    public static function status(): array
    {
        return [
            'provider' => 'github',
            'ecosystem' => 'GITHUB API ECOSYSTEM',
            'family_count' => 12,
            'live_connection_verified' => false,
            'requests_enabled' => false,
        ];
    }
}
