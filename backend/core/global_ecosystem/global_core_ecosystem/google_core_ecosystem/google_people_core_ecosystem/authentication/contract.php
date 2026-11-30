<?php
declare(strict_types=1);

final class GooglePeopleAuthenticationContract
{
    public const PRODUCT_ID = 'contacts';
    public const LIVE_CONNECTION_ENABLED = false;
    public const REQUIRED_SCOPES = [
        'https://www.googleapis.com/auth/contacts.readonly',
    ];

    public static function validTenantContext(array $context): bool
    {
        return isset($context['tenant_id'], $context['actor_id'])
            && is_string($context['tenant_id'])
            && is_string($context['actor_id'])
            && $context['tenant_id'] !== ''
            && $context['actor_id'] !== '';
    }
}
