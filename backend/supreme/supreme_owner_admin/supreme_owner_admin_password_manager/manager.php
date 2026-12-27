<?php
/**
 * SUPREME Owner Admin Password Manager policy entry point.
 * No usernames, passwords, PINs, tokens, or recovery codes are stored here.
 */
declare(strict_types=1);

return [
    'service' => 'SUPREME_OWNER_ADMIN_PASSWORD_MANAGER',
    'status' => 'POLICY_ENTRY_POINT_ONLY',
    'storage_boundary' => 'EXTERNAL_ENCRYPTED_VAULT',
    'raw_credential_storage' => false,
    'public_repository_credentials' => false,
    'vault_unlock_required' => true,
    'login_endpoints' => [
        'GOOGLE' => 'https://google.com',
        'GOOGLE_ACCOUNT' => 'https://account.google.com',
        'DR_RAJESH_KHANDELWAL_IBC_WORDPRESS' => 'http://drrajeshkhandelwalibc.com/wp-admin',
        'DR_RAJESH_KHANDELWAL_IBC_OFFICIAL_WORDPRESS' => 'https://drrajeshkhandelwalibcofficial.com/wp-admin',
        'RAJESH_KHANDELWAL_OFFICIAL_WORDPRESS' => 'https://rajeshkhandelwalofficial.com/wp-admin',
        'RAJESH_KHANDELWAL_WORDPRESS' => 'https://rajeshkhandelwal.com/wp-admin',
    ],
];
