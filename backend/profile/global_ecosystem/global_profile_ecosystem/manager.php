<?php
declare(strict_types=1);

/** Metadata and validation manager for Global Profile Ecosystem. */
final class GlobalProfileEcosystemManager
{
    public const NAME = 'GLOBAL PROFILE ECOSYSTEM';

    private const PROFILE_TYPES = [
        'PERSONAL', 'FAMILY', 'STUDENT', 'PROFESSIONAL', 'EMPLOYEE',
        'FREELANCER', 'BUSINESS', 'COMPANY', 'ORGANIZATION', 'SHOP',
        'FARM', 'SERVICE_PROVIDER', 'CREATOR', 'NON_PROFIT',
    ];

    public function metadata(): array
    {
        return [
            'ecosystem_id' => 'global.profile',
            'name' => 'Global Profile Ecosystem',
            'path' => 'backend/profiles/profile/global_ecosystem/global_profile_ecosystem',
            'status' => 'architecture_scaffold',
            'profile_types' => self::PROFILE_TYPES,
            'uses_existing_profile_service' => true,
            'production_ready' => false,
        ];
    }

    public function validateProfileReference(array $record): array
    {
        foreach (['profile_id', 'master_id', 'profile_name'] as $field) {
            if (!isset($record[$field]) || !is_string($record[$field]) || trim($record[$field]) === '') {
                throw new InvalidArgumentException("Profile requires a non-empty {$field}.");
            }
        }
        $type = strtoupper(trim((string)($record['profile_type'] ?? '')));
        if (!in_array($type, self::PROFILE_TYPES, true)) {
            throw new InvalidArgumentException('Unsupported profile_type.');
        }
        return [
            'profile_id' => trim($record['profile_id']),
            'master_id' => trim($record['master_id']),
            'profile_type' => $type,
            'profile_name' => trim($record['profile_name']),
            'identity_link_validated' => true,
            'persisted' => false,
        ];
    }

    public function readiness(): array
    {
        return [
            'name' => self::NAME,
            'architecture_ready' => true,
            'metadata_validation_ready' => true,
            'runtime_ready' => false,
            'production_ready' => false,
            'status' => 'ARCHITECTURE_SCAFFOLD',
        ];
    }
}
