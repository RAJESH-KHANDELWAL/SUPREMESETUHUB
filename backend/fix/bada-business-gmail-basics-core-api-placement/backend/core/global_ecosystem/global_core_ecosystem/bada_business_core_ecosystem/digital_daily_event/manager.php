<?php
declare(strict_types=1);
/** Dedicated CORE metadata facade for Bada Business link digital_daily_event. */
final class BadaBusinessCoreLinkDigitalDailyEventManager {
    public static function getLinkId(): string { return 'digital_daily_event'; }
    public static function status(): array { return ['success'=>true, 'link_id'=>self::getLinkId(), 'catalogue'=>'BADA_BUSINESS_LINK_REGISTRY', 'mode'=>'READ_ONLY']; }
}
