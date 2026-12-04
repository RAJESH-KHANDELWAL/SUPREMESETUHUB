<?php
declare(strict_types=1);

/**
 * Read-only provider manifest facade for GOOGLE ECOSYSTEM.
 * No Google API requests, authentication or provisioning are performed here.
 */
final class GoogleProviderManager
{
    public const PROVIDER_ID = 'google';
    public const NAME = 'GOOGLE ECOSYSTEM';
    public const MANIFEST_PATH = __DIR__ . '/provider_manifest.json';

    public static function manifest(): array
    {
        $raw = file_get_contents(self::MANIFEST_PATH);
        if ($raw === false) {
            throw new RuntimeException('GOOGLE_PROVIDER_MANIFEST_UNREADABLE');
        }
        $manifest = json_decode($raw, true, 512, JSON_THROW_ON_ERROR);
        if (($manifest['provider']['id'] ?? null) !== self::PROVIDER_ID) {
            throw new UnexpectedValueException('GOOGLE_PROVIDER_MANIFEST_ID_MISMATCH');
        }
        return $manifest;
    }

    public static function status(): array
    {
        $manifest = self::manifest();
        return [
            'provider' => self::PROVIDER_ID,
            'ecosystem' => self::NAME,
            'status' => $manifest['status'] ?? 'UNKNOWN',
            'layer_count' => count($manifest['layers'] ?? []),
            'live_google_connection_verified' => false,
            'remote_requests_performed' => 0,
        ];
    }
}
