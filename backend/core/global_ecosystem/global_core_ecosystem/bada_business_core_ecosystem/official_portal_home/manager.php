<?php
declare(strict_types=1);
/** Dedicated CORE metadata facade for Bada Business link official_portal_home. */
final class BadaBusinessCoreLinkOfficialPortalHomeManager {
    public static function getLinkId(): string { return 'official_portal_home'; }
    public static function status(): array { return ['success'=>true, 'link_id'=>self::getLinkId(), 'catalogue'=>'BADA_BUSINESS_LINK_REGISTRY', 'mode'=>'READ_ONLY']; }
}
