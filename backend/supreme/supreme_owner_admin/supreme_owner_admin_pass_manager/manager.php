<?php
/**
 * SUPREME Owner Admin Pass Manager policy entry point.
 * This file contains policy metadata only, never raw credentials.
 */
declare(strict_types=1);

return [
    'service' => 'SUPREME_OWNER_ADMIN_PASS_MANAGER',
    'status' => 'POLICY_ENTRY_POINT_ONLY',
    'storage_boundary' => 'EXTERNAL_ENCRYPTED_VAULT',
    'raw_credential_storage' => false,
    'public_repository_credentials' => false,
    'vault_unlock_required' => true,
    'credential_recovery' => 'USE_THE_ORIGINAL_PROVIDER_RECOVERY_FLOW',
];
