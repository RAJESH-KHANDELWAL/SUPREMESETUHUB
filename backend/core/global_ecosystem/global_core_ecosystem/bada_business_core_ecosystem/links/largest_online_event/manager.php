<?php
declare(strict_types=1);
/** Dedicated CORE metadata facade for Bada Business link largest_online_event. */
final class BadaBusinessCoreLinkLargestOnlineEventManager {
    public static function getLinkId(): string { return 'largest_online_event'; }
    public static function status(): array { return ['success'=>true, 'link_id'=>self::getLinkId(), 'catalogue'=>'BADA_BUSINESS_LINK_REGISTRY', 'mode'=>'READ_ONLY']; }
}
