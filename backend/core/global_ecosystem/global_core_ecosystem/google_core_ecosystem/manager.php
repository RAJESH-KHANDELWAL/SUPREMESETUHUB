<?php
declare(strict_types=1);

/**
 * PHP entry point for the Google Core Ecosystem contract.
 *
 * This is an interoperability facade only. Python remains the canonical
 * metadata orchestrator; this file does not call Google APIs or OAuth.
 */
require_once dirname(__DIR__, 4) . '/php/global_ecosystem/global_php_ecosystem/google_php_ecosystem/GoogleCoreContract.php';
require_once dirname(__DIR__, 4) . '/php/global_ecosystem/global_php_ecosystem/google_php_ecosystem/GoogleCoreDomainContract.php';

final class GoogleCoreManager
{
    /**
     * Return the provider -> Google work -> Core hierarchy using the existing
     * Core domain registry. PHP exposes the same stable hierarchy labels.
     */
    public static function providerHierarchy(): array
    {
        return [
            'provider' => 'Google',
            'provider_work' => 'Google products, platforms, services and operations',
            'core_ecosystem' => 'GOOGLE CORE ECOSYSTEM',
            'core_path' => 'backend/core/global_ecosystem/global_core_ecosystem/google_core_ecosystem',
            'domain_registry' => 'domain_catalog.py',
            'manager' => 'manager.py',
        ];
    }

    public static function normalizeResult(array $payload): array
    {
        return GoogleCoreContract::fromArray($payload)->toArray();
    }

    public static function normalizeJson(string $json): string
    {
        return GoogleCoreContract::fromJson($json)->toJson();
    }

    public static function isLiveConnectionVerified(array $payload): bool
    {
        return GoogleCoreContract::fromArray($payload)->isLiveConnectionVerified();
    }
}
