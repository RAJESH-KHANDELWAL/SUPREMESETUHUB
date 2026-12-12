<?php
declare(strict_types=1);
/** Dedicated CORE metadata facade for Bada Business link business_tales_page. */
final class BadaBusinessCoreLinkBusinessTalesPageManager {
    public static function getLinkId(): string { return 'business_tales_page'; }
    public static function status(): array { return ['success'=>true, 'link_id'=>self::getLinkId(), 'catalogue'=>'BADA_BUSINESS_LINK_REGISTRY', 'mode'=>'READ_ONLY']; }
}
