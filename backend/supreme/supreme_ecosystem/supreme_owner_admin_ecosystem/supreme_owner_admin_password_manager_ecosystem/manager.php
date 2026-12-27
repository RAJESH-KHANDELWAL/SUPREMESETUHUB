<?php
/**
 * SUPREME ECOSYSTEM password manager integration policy.
 * Credential values are not stored or exposed by this file.
 */
declare(strict_types=1);

return [
    'service' => 'SUPREME_OWNER_ADMIN_PASSWORD_MANAGER_ECOSYSTEM',
    'parent_service' => 'SUPREME_OWNER_ADMIN_PASSWORD_MANAGER',
    'status' => 'POLICY_INTEGRATION_ONLY',
    'raw_credential_storage' => false,
    'public_repository_credentials' => false,
    'vault_unlock_required' => true,
];
