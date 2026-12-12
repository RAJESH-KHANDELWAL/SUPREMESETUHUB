<?php
declare(strict_types=1);
/** Dedicated CORE metadata facade for Bada Business link customer_portal. */
final class BadaBusinessCoreLinkCustomerPortalManager {
    public static function getLinkId(): string { return 'customer_portal'; }
    public static function status(): array { return ['success'=>true, 'link_id'=>self::getLinkId(), 'catalogue'=>'BADA_BUSINESS_LINK_REGISTRY', 'mode'=>'READ_ONLY']; }
}
