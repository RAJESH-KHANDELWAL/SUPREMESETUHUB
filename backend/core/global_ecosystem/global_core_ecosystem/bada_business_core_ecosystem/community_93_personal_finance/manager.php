<?php
declare(strict_types=1);
/** Dedicated CORE metadata facade for Bada Business link community_93_personal_finance. */
final class BadaBusinessCoreLinkCommunity93PersonalFinanceManager {
    public static function getLinkId(): string { return 'community_93_personal_finance'; }
    public static function status(): array { return ['success'=>true, 'link_id'=>self::getLinkId(), 'catalogue'=>'BADA_BUSINESS_LINK_REGISTRY', 'mode'=>'READ_ONLY']; }
}
