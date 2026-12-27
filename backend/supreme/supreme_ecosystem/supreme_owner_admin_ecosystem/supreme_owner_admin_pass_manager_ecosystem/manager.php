<?php
/**
 * SUPREME ECOSYSTEM pass manager integration policy.
 * This file stores policy metadata only, never credential values.
 */
declare(strict_types=1);

return [
    'service' => 'SUPREME_OWNER_ADMIN_PASS_MANAGER_ECOSYSTEM',
    'parent_service' => 'SUPREME_OWNER_ADMIN_PASS_MANAGER',
    'status' => 'POLICY_INTEGRATION_ONLY',
    'raw_credential_storage' => false,
    'public_repository_credentials' => false,
    'vault_unlock_required' => true,
];
