<?php
declare(strict_types=1);

/** Metadata-only manager paired with the Python domain entry point. */
return new class {
    public function getMetadata(): array
    {
        return [
            'vendor' => 'Anthropic',
            'domain_id' => 'ADMIN_WORKSPACES',
            'package' => 'anthropic_admin_workspaces_core_ecosystem',
            'api_package' => 'backend/api/global_ecosystem/global_api_ecosystem/anthropic_api_ecosystem',
            'api_calls_enabled' => false,
            'live_connection_verified' => false,
        ];
    }
};
