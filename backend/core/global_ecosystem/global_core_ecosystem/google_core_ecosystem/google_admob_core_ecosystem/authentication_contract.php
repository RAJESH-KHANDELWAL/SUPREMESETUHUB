<?php
declare(strict_types=1);

/** Authentication boundary metadata only; OAuth execution belongs to the API layer. */
final class GoogleAdMobAuthenticationContract
{
    public const PRODUCT_ID = 'google_admob';
    public const LIVE_CONNECTION_ENABLED = false;

    public static function validContext(array $context): bool
    {
        return isset($context['tenant_id'], $context['actor_id'])
            && is_string($context['tenant_id'])
            && is_string($context['actor_id'])
            && $context['tenant_id'] !== ''
            && $context['actor_id'] !== '';
    }
}
