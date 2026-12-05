<?php
declare(strict_types=1);

/** Flat authentication contract; credentials and token storage belong to the API layer. */
final class GooglePhotosProductAuthenticationContract
{
    public const PRODUCT_ID = 'photos';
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
